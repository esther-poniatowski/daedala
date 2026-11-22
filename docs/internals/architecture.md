# Architecture

The initialized repository separates its Python package from the supporting artifacts. Supporting artifacts include tests and documentation. Files under `config/` govern tools for contributors. Release metadata appears separately.

The [conditional assurance-and-planning model](../methodology/obligation-graph.md) defines the authoritative strata, inference boundaries, and control procedure. The [methodology kernel](../methodology/conceptual-kernel.md) defines their shared objects. The Python representation remains open. A future architecture decision must choose the implementation mechanisms. No implementation mechanism can become normative by default.
