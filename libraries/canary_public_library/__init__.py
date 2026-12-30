from koios_component_builder import ComponentLibrary

from .add_two import AddTwo


class CanaryPublicLibrary(ComponentLibrary):
    """A test of the Ai-OPs Marketplace workflow. It is not for use on a site."""

    name = "canary-public-library"
    major = 0
    minor = 1
    patch = 4
    description = "A test of the Ai-OPs Marketplace workflow"
    components = [AddTwo]
