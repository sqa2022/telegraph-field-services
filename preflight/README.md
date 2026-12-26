# Connectivity tests

These files collect independent GET endpoints into small test groups for Anjoman's Validate endpoints button. Each endpoint carries its own original URL via the documented endpoint_base_url override. [Checksums and expected paths](index.json).

Use a single test group at a time. Compare each returned path and HTTP status. Do not register these files as miners or count them as additional contributions. They exercise reachability and parameter declarations only. The individual configurations in [miners](../miners) contain the actual request and response mappings. Use the [live replay](../README.md) to test real input values, especially for endpoints that reject the sandbox probes.

The sandbox requires a top-level mapping for each intent. Each group selects its first matching endpoint for this purpose. Other endpoints in the same group participate only in HTTP probes. Each standalone definition supplies its own complete mapping. The sandbox may accept a 4xx response. Treat it as a failed data fetch. Back off if rate limited.
