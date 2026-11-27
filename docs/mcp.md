# Use with AI assistants

`dealwarden mcp` is a Model Context Protocol server over stdio. Install the package first.

## Claude Code

```bash
claude mcp add dealwarden -- dealwarden mcp --data /full/path/to/data
```

## Other MCP clients

```json
{"mcpServers": {"dealwarden": {"command": "dealwarden", "args": ["mcp", "--data", "/full/path/to/data"]}}}
```

## Tools

| Tool | Changes data | Available |
|---|---|---|
| `get_brief` | no | always |
| `list_rows` | no | always |
| `add_row` | yes | with `--allow-writes` |
| `update_row` | yes, one row | with `--allow-writes` |
| `snooze_action` | yes | with `--allow-writes` |

The server is **read-only by default** and only reads the folder you start it with. Whatever your assistant reads is sent to that assistant's provider under its terms.

Then ask: "Which deals should I follow up today?"

## Skill and agent

Copy `skills/dealwarden` into your skills folder (for Claude Code, `~/.claude/skills/`). The agent in `.claude/agents/dealwarden.md` is picked up when you work inside this repository.
