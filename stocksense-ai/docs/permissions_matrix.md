# StockSense Permission Matrix

| Capability | Admin | Inventory Manager | Purchase Manager | Analyst | Warehouse Employee | Portal |
|---|---:|---:|---:|---:|---:|---:|
| Public website | Yes | Yes | Yes | Yes | Yes | Yes |
| Account settings | Yes | Yes | Yes | Yes | Yes | Own |
| View forecasts | Yes | Yes | Yes | Yes | Limited | No |
| Generate forecasts | Yes | Yes | No | Yes | No | No |
| View inventory risks | Yes | Yes | Yes | Yes | Warehouse only | No |
| Generate purchase recommendations | Yes | Yes | Yes | Yes | No | No |
| Approve/reject recommendations | Yes | No | Yes | No | No | No |
| Create draft RFQ | Yes | No | Yes | No | No | No |
| Confirm purchase order | Native purchase permissions | Native purchase permissions | Native purchase permissions | No | No | No |
| Read security events | Yes | No | No | Own | Own | Own |

This matrix is descriptive. Effective access is enforced by Odoo ACLs and record rules; row-level warehouse restrictions must be tested per deployment.
