# Docker MCP Catalog drafts

Entry files for the nine hosted SportsDataHQ MCP servers, in the format of docker/mcp-registry for remote servers
(`servers/<name>/server.yaml`, `tools.json` as an empty array, `readme.md` with the docs link). Nothing here has been submitted.

Follows the contributing guide, section "Adding a Remote MCP Server". The servers authenticate with an `x-api-key`
header, so each entry uses the `config.secrets` plus `remote.headers` pattern (as `servers/context7` does) rather than OAuth.

Before opening the pull request:

1. Fork docker/mcp-registry, copy `servers/*` from this folder into it.
2. Run `task catalog -- <name>`, then `docker mcp catalog import $PWD/catalogs/<name>/catalog.yaml` and
   `docker mcp server enable <name>`; call one tool with a test key.
3. Confirm `meta.category` against the registry's accepted categories (this draft uses `data`).
4. Share a test key with Docker through the form linked in the contributing guide (reviewers require test credentials).
5. Open one pull request per server (or one for all nine) titled "Add <Name> remote server".

Entries: puckapi (NHL), endzoneapi (NFL), dunkapi (NBA), fastballapi (MLB), strikerapi (soccer), acesapi (tennis),
birdieapi (golf), fighterapi (MMA), yorkerapi (cricket).
