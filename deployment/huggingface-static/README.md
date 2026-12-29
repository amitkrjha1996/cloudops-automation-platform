# Hugging Face Static Space preview

This folder contains a standalone static portfolio preview of CloudOps Automation Platform.

## Deploy

1. Create a new Hugging Face Space and select **Static** as the SDK.
2. In this directory, use the **index.html** file as the Space's root `index.html`.
3. Copy the full contents of this directory's `README.md` into the Space's root `README.md`.
4. Upload both files to the Space repository and wait for the build.
5. Open the Space URL.

The static preview is intentionally separate from the full FastAPI application. It uses illustrative synthetic records and does not call API endpoints or perform credential operations. The full backend, Docker setup, Terraform, CI and monitoring code remain in the main GitHub repository.
