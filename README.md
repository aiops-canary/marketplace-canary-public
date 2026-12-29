# Ai-OPs Marketplace canary, public

This repository is a test. Ai-OPs uses it to try each version of its
[Marketplace workflow](https://github.com/Ai-Ops-Inc/marketplace-publish) before
publishers get that version. Nothing here is a product, and nothing here is
published on the Ai-OPs Marketplace. Its releases leave drafts that only Ai-OPs sees.

| Folder | What it holds |
| --- | --- |
| `libraries/canary_public_library` | A component library with one component, which adds two numbers |
| `stacks/canary_public_stack` | A stack with one small Python package, `crc` |
| `.github/workflows/marketplace.yml` | The file that calls the Marketplace workflow |

The workflow file names one exact commit of the Marketplace workflow. Test
releases of the workflow are tried that way, before `v1` names them.
