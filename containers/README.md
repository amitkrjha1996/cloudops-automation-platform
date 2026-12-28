# Golden image templates

These Dockerfiles are reusable starting points, not yet application-specific release images.

| Image | Base | Intended use |
|---|---|---|
| .NET | .NET 10 SDK + ASP.NET runtime | Build and run .NET services |
| Node.js | Node 22 slim | Production Node services |
| React | Node 22 build + unprivileged NGINX | Static React frontend |

## Build notes

- Build from the relevant application directory and supply a real application source tree.
- The .NET image expects PROJECT_FILE and an output assembly matching APP_NAME.dll. Replace the entrypoint placeholder for your application.
- Node.js requires a package-lock.json and a server.js entrypoint.
- React expects npm run build to produce dist/.
- Scan built images with Trivy, generate an SBOM, and sign release artifacts before publishing.
- Pin base images by digest for controlled production releases.
