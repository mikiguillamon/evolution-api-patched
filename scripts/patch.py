import pathlib, subprocess
root = pathlib.Path(__file__).resolve().parents[1]
source = root / "upstream"
expected = (root / "upstream.commit").read_text().strip()
assert subprocess.check_output(["git","-C",str(source),"rev-parse","HEAD"],text=True).strip() == expected
p = source / "src/api/abstract/abstract.router.ts"
old = "    if (request?.query && Object.keys(request.query).length > 0) {\n      Object.assign(instance, request.query);\n    }\n\n    if (request.originalUrl.includes('/instance/create')) {\n      Object.assign(instance, body);\n    }\n\n"
new = "    // JFF backport: preserve the identity already checked by the auth guard.\n    const route = request.route?.path;\n    const isCreate = request.method === 'POST' && request.baseUrl === '/instance' && route === '/create';\n    const isFetch = request.method === 'GET' && request.baseUrl === '/instance' && route === '/fetchInstances';\n    const merge = (input: Record<string, any> | undefined, allowedIdentity: readonly string[] = []) => {\n      for (const [key, value] of Object.entries(input ?? {})) {\n        if (['__proto__', 'constructor', 'prototype'].includes(key)) continue;\n        if (['instanceName', 'instanceId'].includes(key) && !allowedIdentity.includes(key)) continue;\n        Object.assign(instance, { [key]: value });\n      }\n    };\n    merge(request.query, isFetch ? ['instanceName', 'instanceId'] : []);\n    if (isCreate) merge(body, ['instanceName']);\n\n"
s = p.read_text()
if s.count(old) != 1: raise SystemExit("Patch context mismatch; review upstream before building")
p.write_text(s.replace(old,new,1))
