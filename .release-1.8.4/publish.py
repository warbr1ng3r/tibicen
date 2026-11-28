from pathlib import Path
import hashlib, json, os, urllib.request, urllib.parse
D = Path(__file__).resolve().parent
E = json.loads((D / "expected.json").read_text())
BASE = "https://api.github.com/repos/warbr1ng3r/tibicen/"
assert os.environ["GITHUB_REPOSITORY"] == "warbr1ng3r/tibicen"
assert os.environ["GITHUB_REF"] == "refs/heads/codex/release-1.8.4-ops-20261128"
assert os.environ["GITHUB_RUN_ATTEMPT"] == "1"
HEADERS = {"Authorization": "Bearer " + os.environ["GH_TOKEN"], "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2026-03-10", "User-Agent": "Tibicen-release-1.8.4"}
def api(path, data=None, method=None, upload=None):
    url = BASE + path
    headers = dict(HEADERS)
    if upload is not None:
        url = "https://uploads.github.com/repos/warbr1ng3r/tibicen/" + path
        payload = upload
        headers["Content-Type"] = "application/octet-stream"
    else:
        payload = json.dumps(data).encode() if data is not None else None
        if payload is not None: headers["Content-Type"] = "application/json"
    with urllib.request.urlopen(urllib.request.Request(url, data=payload, headers=headers, method=method), timeout=60) as response:
        return None if response.status == 204 else json.load(response)
phase = 'start'
try:
    phase = 'payload-hashes'
    for name, digest in E["assets"].items():
        assert hashlib.sha256((D / name).read_bytes()).hexdigest() == digest, name
    phase = 'merged-pull-request'
    pull = api('pulls/2')
    assert pull['merged'] is True and pull['head']['sha'] == E['source']
    assert pull['base']['ref'] == 'main'
    if pull.get('merge_commit_sha') is not None:
        assert pull['merge_commit_sha'] == E['merge']
    merged = api('commits/main')
    assert merged['sha'] == E['merge']
    assert [p['sha'] for p in merged['parents']] == ['eee6a4d998f33d035bfcaffe865b9d16fe3eb93b', E['source']]
    assert merged['commit']['tree']['sha'] == api('commits/' + E['source'])['commit']['tree']['sha']
    phase = 'checks-on-pr-and-main'
    for run, sha, event in [(E['prCheck'], E['source'], 'pull_request'), (E['mainCheck'], E['merge'], 'push')]:
        result = api(f'actions/runs/{run}')
        assert result['head_sha'] == sha and result['status'] == 'completed' and result['conclusion'] == 'success'
        assert result['event'] == event and result['path'] == '.github/workflows/ci.yml'
    phase = 'source-checks'
    assert len(E["checks"]) == 2 and len(set(E["checks"])) == 2
    for run, workflow in zip(E["checks"], ["ci.yml", "platforms.yml"], strict=True):
        result = api(f"actions/runs/{run}")
        assert result["head_sha"] == E["source"] and result["conclusion"] == "success"
        assert result["status"] == "completed" and result["head_branch"] == E["sourceBranch"]
        assert result["event"] == "workflow_dispatch" and result["run_attempt"] == 1
        assert result["path"] == ".github/workflows/" + workflow
    phase = 'platform-jobs'
    response = api(f"actions/runs/{E['checks'][1]}/jobs?per_page=100")
    jobs = response["jobs"]
    names = {f"standalone ({host}, {node})" for host in ["macos-15", "ubuntu-24.04", "windows-2022"] for node in ["22.20.0", "24.15.0"]}
    assert response["total_count"] == 6 and len(jobs) == 6
    assert {j["name"] for j in jobs} == names
    assert all(j["status"] == "completed" and j["conclusion"] == "success" for j in jobs)
    phase = 'tag-identity'
    ref = api("git/ref/tags/v1.8.4")
    assert ref["object"]["type"] == "tag" and ref["object"]["sha"] == E["tagObject"]
    assert api("git/tags/" + E["tagObject"])["object"]["sha"] == E["distribution"]
    previous = json.loads((D / "previous-release.json").read_text())
    def check_previous():
        r = api("releases/tags/v1.8.3")
        assert all(r[k] == previous[k] for k in ["id", "published_at", "tag_name", "name", "body", "draft", "prerelease"])
        assert [{k:a.get(k) for k in ["id","name","size","digest"]} for a in r["assets"]] == previous["assets"]
    check_previous()
    phase = 'draft-selection'
    releases = api("releases?per_page=100")
    candidates = [r for r in releases if r["tag_name"] == "v1.8.4" or r["name"] == "Tibicen 1.8.4 — writable project memory"]
    assert len(candidates) <= 1, "Ambiguous release draft"
    body = {"tag_name":"v1.8.4", "target_commitish":E["distribution"], "name":"Tibicen 1.8.4 — writable project memory", "body":(D/"release-notes.md").read_text(), "draft":True, "prerelease":False}
    phase = 'draft-write'
    if candidates:
        release = candidates[0]
        assert release["draft"], "Refuse to modify a published release"
        release = api(f"releases/{release['id']}", body, "PATCH")
    else:
        release = api("releases", body, "POST")
    rid = release["id"]
    phase = 'asset-list'
    existing = {a["name"]:a for a in api(f"releases/{rid}/assets")}
    assert set(existing).issubset(E["assets"]), "Unexpected draft asset"
    phase = 'asset-upload'
    for name, digest in E["assets"].items():
        if name in existing:
            assert existing[name]["digest"] == "sha256:" + digest and existing[name]["state"] == "uploaded"
        else:
            result = api(f"releases/{rid}/assets?name=" + urllib.parse.quote(name), method="POST", upload=(D/name).read_bytes())
            assert result["digest"] == "sha256:" + digest and result["state"] == "uploaded"
    assets = api(f"releases/{rid}/assets")
    assert len(assets) == 3
    assert {a["name"]:a["digest"] for a in assets} == {n:"sha256:"+v for n,v in E["assets"].items()}
    check_previous()
    phase = 'publish'
    release = api(f"releases/{rid}", {"draft":False,"make_latest":"true"}, "PATCH")
    assert not release["draft"] and release["tag_name"] == "v1.8.4" and release["published_at"]
    check_previous()
    print(json.dumps({"releaseId":rid,"url":release["html_url"],"publishedAt":release["published_at"],"assets":[{k:a[k] for k in ["id","name","digest","size"]} for a in assets]}))
except Exception as error:
    detail = str(error)
    if hasattr(error, 'read'):
        try: detail = json.loads(error.read()).get('message', detail)
        except Exception: pass
    detail = detail.replace(os.environ['GH_TOKEN'], '[REDACTED]').replace('\n', ' ')
    print('::error title=Publication guard::' + phase + ': ' + type(error).__name__ + ': ' + detail, flush=True)
    raise
