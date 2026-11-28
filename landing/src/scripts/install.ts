export const managers = {
  npm: 'npx',
  pnpm: 'pnpm dlx',
  yarn: 'yarn dlx',
} as const;
export type Manager = keyof typeof managers;

export function installationCommand(manager: Manager): string {
  return `${managers[manager]} skills@1.7.4 add https://github.com/warbr1ng3r/tibicen/tree/0b72ed2ffe390ebbcae4feb3e4355fdbeb1e9060 -g --agent universal --skill tibicen-init tibicen-adopt --copy`;
}
