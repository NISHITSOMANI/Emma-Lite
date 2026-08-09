# Architecture Documentation — Plugin Manifest Specifications

This document defines the schema and metadata format required for EMMA-Lite plugins.

---

## Manifest Format (`plugin.json`)

Each plugin must include a `plugin.json` file in its root directory containing metadata and runtime information.

### Schema Fields

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `name` | `string` | Yes | Unique identifier for the plugin (e.g. `calculator_plugin`). |
| `version` | `string` | Yes | Semantic version string (e.g. `1.0.2`). |
| `description` | `string` | No | Short explanation of what the plugin does. |
| `entrypoint` | `string` | Yes | Name of the primary Python entry file (relative to plugin folder). |
| `permissions` | `array of strings` | No | Required permission scopes for the plugin (e.g., `["network", "disk"]`). |

---

## Example Manifest

```json
{
  "name": "weather_assistant",
  "version": "1.0.0",
  "description": "Allows EMMA to look up regional weather forecasts for clinics.",
  "entrypoint": "weather.py",
  "permissions": [
    "network"
  ]
}
```
