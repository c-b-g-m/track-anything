# Dashboard (Python implementation)

The dashboard is a Next.js app and only ships in the **TypeScript implementation** at:

```
implementations/typescript/outputs/dashboard/
```

If you picked the Python pipeline + email path but you also want a dashboard, deploy the Next.js dashboard separately (e.g., to Vercel) and point it at the same Supabase instance your Python pipeline writes to. They share the schema in [`schema.sql`](./schema.sql).

This is the canonical pattern — there's no duplicate Python dashboard to maintain.

See [`../../../docs/stack-decision.md`](../../../docs/stack-decision.md) for the full mixing-implementations explanation.
