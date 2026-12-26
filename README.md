# Field Services for Telegraph

Look up a water gauge, check the legal name behind a registry entry or recover the DOI of a paper. Every integration is a standalone, keyless GET mapping. Download just its `miner.yaml` to inspect it. [Jump to the inventory](#inventory) · [Sandbox results for all 129 paths](CHECKS.md).

## Two-minute demo

Use Python 3.10 or newer. The first check runs offline. Each remaining command makes one public HTTPS request. Try another term in the same format to exercise a new input.

```sh
python -m pip install PyYAML==6.0.3
python check.py
python check.py french-communes Paris
python check.py med-index "satellite imaging"
python check.py canada-fixing
python check.py rust-crates chrono
python check.py coinbase-spot LTC
```

The France API returns several prefix matches for Paris. The replay puts the exact commune first. For Europe PMC, compare the titles against the source URL printed by the command. The Bank of Canada observation is a daily fixing in CAD per USD. It may lag a live quote. A cryptocurrency quote is specific to its venue and time. Try `python check.py coinbase-spot BTC/EUR` for a rejected pair. The client must reject it before contacting the exchange.

## What the checks cover

* [Examples](examples.json) records two successful reads per source with request parameters, UTC times, response lengths, elapsed milliseconds and a short field sample. Fixed FX pairs have repeated observations of the same pair. Times include network transit from the test client. Search order and values can change.
* The offline check verifies each SHA-256, method, destination, parameter encoding, constant, intent field and malformed-input case. Live mode prints evidence fields for human inspection. The raw source may include near matches or discussion replies. Confirm the requested identity and the source date before using a record.
* The [discovery log](discovery.json) contains projected request and result fields from free `telegraph_intent` MCP calls on Sepolia. Use the canonical intent as the lookup key. These calls check interface compatibility. Direct upstream checks exercise retrieval independently of the node's request generation and scoring. This inventory covers source integrations. On-chain activation and contest acceptance are tracked separately.
* Keep the endpoint scoped to the publisher, subject and input format in its description. Government records cover a jurisdiction. A package registry covers its ecosystem. A specialist index should decline an out-of-scope question. Where a search has no exact match, do not infer a positive result from the first hit. Missing fields and empty results should stay missing. Field samples are truncated at 84 characters.

## Operation and rights

No paid API key or hosted proxy was used for these checks. The miner files request at most one call per second per integration, with a short cache for market and time data. All callers must observe each publisher's aggregate quotas and use conditions, including attribution and commercial restrictions. Stop on 429 and honor Retry-After. On shared hosts, coordinate requests across services. The network floor and refundable registration bond, if configured, are separate from source access.

The [MIT license](LICENSE) covers the original code and mappings. Upstream data and names belong to their respective publishers. Follow the source links for their current access terms. Preserve attribution for OpenStreetMap contributors and Open Food Facts (ODbL), Wikimedia projects and their authors, and ExchangeRate-API. Media entries are references only. Check the individual record for reuse rights. No protected evaluation items are included.

## Inventory

Each entry links the standalone definition and the first live source request. The second request is available through `python check.py SLUG --second`. The final column shows observed round-trip times in milliseconds.

### ACADEMIC_SEARCH_GENERAL (3)

Service | First example | Latency (ms)
---|---|---:
[Europe PMC article lookup](miners/med-index/miner.yaml) | [digital twin](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=digital%20twin&format=json&pageSize=5&resultType=lite) | 8344 / 7390
[DOAJ open journal articles](miners/oa-journals/miner.yaml) | [solar](https://doaj.org/api/search/articles/solar?pageSize=5) | 5375 / 5109
[OpenAlex scholarly works](miners/works-lens/miner.yaml) | [graph coloring](https://api.openalex.org/works?search=graph%20coloring&per_page=5&select=id,title,doi,publication_year,type) | 5266 / 5406

### CORPORATE_REGISTRY_LOOKUP_GENERAL (3)

Service | First example | Latency (ms)
---|---|---:
[French company registry](miners/fr-register/miner.yaml) | [Renault](https://recherche-entreprises.api.gouv.fr/search?q=Renault&per_page=4) | 7500 / 6671
[GLEIF legal entity register](miners/gov-lei/miner.yaml) | [Apple](https://api.gleif.org/api/v1/lei-records?filter%5Bentity.legalName%5D=Apple&page%5Bsize%5D=4) | 5969 / 5813
[Norwegian register of enterprises](miners/norway-register/miner.yaml) | [Equinor](https://data.brreg.no/enhetsregisteret/api/enheter?navn=Equinor&size=4) | 6375 / 6328

### CRYPTO_PRICE_USD (7)

Service | First example | Latency (ms)
---|---|---:
[Bitfinex USD ticker](miners/bitfinex-usd/miner.yaml) | [BTC](https://api-pub.bitfinex.com/v2/ticker/tBTCUSD) | 4734 / 4719
[Bitso USD market](miners/bitso-book/miner.yaml) | [btc](https://api.bitso.com/v3/ticker/?book=btc_usd) | 5063 / 4953
[Bitstamp USD trades](miners/bitstamp-usd/miner.yaml) | [btc](https://www.bitstamp.net/api/v2/ticker/btcusd/) | 4969 / 4718
[Coinbase dollar spot](miners/coinbase-spot/miner.yaml) | [BTC](https://api.coinbase.com/v2/prices/BTC-USD/spot) | 4953 / 4890
[CoinGecko symbol prices](miners/gecko-symbol/miner.yaml) | [btc](https://api.coingecko.com/api/v3/simple/price?symbols=btc&vs_currencies=usd) | 5140 / 5016
[Gemini dollar quote](miners/gemini-spot/miner.yaml) | [btc](https://api.gemini.com/v1/pubticker/btcusd) | 5782 / 5562
[Kraken USD last trade](miners/kraken-book/miner.yaml) | [BTC](https://api.kraken.com/0/public/Ticker?pair=BTCUSD) | 5156 / 4688

### EVENT_OUTCOME_RESOLUTION_GENERAL (1)

Service | First example | Latency (ms)
---|---|---:
[USGS event archive](miners/usgs-quake/miner.yaml) | [us1000gcii](https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&eventid=us1000gcii) | 5718 / 5922

### FINANCIAL_DATA_GENERAL (2)

Service | First example | Latency (ms)
---|---|---:
[CoinLore asset table](miners/coinlore-ticker/miner.yaml) | [90](https://api.coinlore.net/api/ticker/?id=90) | 6485 / 5094
[CoinPaprika asset metrics](miners/paprika-market/miner.yaml) | [btc-bitcoin](https://api.coinpaprika.com/v1/tickers/btc-bitcoin) | 4875 / 4719

### FX_NOW_CAD (2)

Service | First example | Latency (ms)
---|---|---:
[Bank of Canada USD CAD](miners/canada-fixing/miner.yaml) | [CAD](https://www.bankofcanada.ca/valet/observations/FXUSDCAD/json?recent=1) | 4907 / 4735
[Currency API USD CAD daily](miners/daily-cad/miner.yaml) | [CAD](https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/usd.json) | 4891 / 4844

### FX_NOW_EUR (2)

Service | First example | Latency (ms)
---|---|---:
[Frankfurter dollar euro reference](miners/frankfurter-euro/miner.yaml) | [EUR](https://api.frankfurter.dev/v1/latest?base=USD&symbols=EUR) | 4875 / 4704
[VATcomply dollar euro rates](miners/vat-euro/miner.yaml) | [EUR](https://api.vatcomply.com/rates?base=USD&symbols=EUR) | 5344 / 5265

### FX_NOW_SEK (1)

Service | First example | Latency (ms)
---|---|---:
[Open ER dollar krona reference](miners/er-krona/miner.yaml) | [SEK](https://open.er-api.com/v6/latest/USD) | 5562 / 5437

### NEWS_SEARCH_GENERAL (4)

Service | First example | Latency (ms)
---|---|---:
[DEV engineering posts](miners/engineering-posts/miner.yaml) | [javascript](https://dev.to/api/articles?tag=javascript&per_page=4) | 5359 / 5031
[Federal Register notices](miners/federal-register/miner.yaml) | [railroad](https://www.federalregister.gov/api/v1/documents.json?conditions%5Bterm%5D=railroad&per_page=5&order=newest) | 5313 / 5266
[Hacker News stories](miners/hn-stories/miner.yaml) | [compiler](https://hn.algolia.com/api/v1/search_by_date?query=compiler&tags=story&hitsPerPage=5) | 10422 / 6265
[Spaceflight news wires](miners/space-news/miner.yaml) | [Lunar](https://api.spaceflightnewsapi.net/v4/articles/?search=Lunar&limit=5) | 5985 / 5578

### RESEARCH_QUERY_GENERAL (59)

Service | First example | Latency (ms)
---|---|---:
[Aviation Weather Center observations](miners/aviation-observations/miner.yaml) | [KJFK](https://aviationweather.gov/api/data/metar?ids=KJFK&format=json) | 5094 / 6969
[National Bank of Poland daily fixings](miners/bank-poland/miner.yaml) | [usd](https://api.nbp.pl/api/exchangerates/rates/a/usd/?format=json) | 6000 / 5422
[Open Library book editions](miners/books-shelf/miner.yaml) | [urban planning](https://openlibrary.org/search.json?q=urban%20planning&limit=5&fields=title,author_name,first_publish_year,key,isbn&language=eng) | 8047 / 7297
[Brazil IBGE municipalities](miners/brasil-places/miner.yaml) | [3550308](https://servicodados.ibge.gov.br/api/v1/localidades/municipios/3550308) | 5234 / 5641
[Homebrew formula metadata](miners/brew-formulas/miner.yaml) | [jq](https://formulae.brew.sh/api/formula/jq.json) | 5203 / 5203
[Norway transit geocoder](miners/bus-stops/miner.yaml) | [Bergen](https://api.entur.io/geocoder/v1/autocomplete?text=Bergen&size=4) | 7313 / 5828
[Cleveland art provenance](miners/cleveland-art/miner.yaml) | [landscape](https://openaccess-api.clevelandart.org/api/artworks/?q=landscape&limit=4) | 6171 / 6406
[Conda package catalog](miners/conda-projects/miner.yaml) | [tomli](https://api.anaconda.org/package/conda-forge/tomli) | 5422 / 5469
[Debian source release history](miners/debian-versions/miner.yaml) | [sed](https://sources.debian.org/api/src/sed/) | 5391 / 5234
[English dictionary definitions](miners/dictionary-meanings/miner.yaml) | [harbour](https://api.dictionaryapi.dev/api/v2/entries/en/harbour) | 5172 / 5359
[Earth resource publications](miners/earth-data-geo/miner.yaml) | [landslides](https://pubs.usgs.gov/pubs-services/publication/?q=landslides&page_size=4&mimeType=json) | 5657 / 5610
[NASA Earthdata collection search](miners/earth-images/miner.yaml) | [land surface temperature](https://cmr.earthdata.nasa.gov/search/collections.json?keyword=land%20surface%20temperature&page_size=4) | 6641 / 6641
[US college directory](miners/education-directory/miner.yaml) | [166027](https://educationdata.urban.org/api/v1/college-university/ipeds/directory/2022/?unitid=166027) | 5531 / 5625
[Canadian weather stations](miners/environment-canada/miner.yaml) | [TORONTO](https://api.weather.gc.ca/collections/climate-stations/items?f=json&STATION_NAME=TORONTO&limit=5) | 5735 / 5391
[Eurostat statistical table](miners/eu-statistics/miner.yaml) | [FR](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/demo_pjan?lang=en&age=TOTAL&sex=T&geo=FR&sinceTimePeriod=2018) | 5766 / 5875
[US government spending agencies](miners/federal-agencies/miner.yaml) | [080](https://api.usaspending.gov/api/v2/agency/080/) | 4953 / 4875
[Flathub desktop packages](miners/flatpak-apps/miner.yaml) | [org.gimp.GIMP](https://flathub.org/api/v2/appstream/org.gimp.GIMP) | 6000 / 5844
[France municipality codes](miners/french-communes/miner.yaml) | [Paris](https://geo.api.gouv.fr/communes?nom=Paris&fields=nom,code,population,codeDepartement&limit=5) | 6703 / 5640
[Open-Meteo place resolution](miners/geocoded-places/miner.yaml) | [Brisbane](https://geocoding-api.open-meteo.com/v1/search?name=Brisbane&count=5&language=en&format=json) | 5953 / 5906
[HAL French research archive](miners/hal-reports/miner.yaml) | [robotics](https://api.archives-ouvertes.fr/search/?q=robotics&fl=title_s,uri_s,producedDateY_i&rows=4&wt=json) | 7156 / 5657
[Hugging Face dataset registry](miners/hface-datasets/miner.yaml) | [common_voice](https://huggingface.co/api/datasets?search=common_voice&limit=5&sort=downloads) | 4969 / 4906
[IETF standards tracker](miners/ietf-docs/miner.yaml) | [rfc9110](https://datatracker.ietf.org/api/v1/doc/document/?name=rfc9110&format=json) | 5391 / 5297
[RFC Editor publication facts](miners/ietf-rfc/miner.yaml) | [rfc8259](https://www.rfc-editor.org/rfc/rfc8259.json) | 5047 / 4938
[IMF DataMapper country series](miners/imf-economy/miner.yaml) | [JPN](https://www.imf.org/external/datamapper/api/v1/NGDP_RPCH/JPN?periods=2019,2020,2021,2022,2023) | 5359 / 5203
[World Bank development indicators](miners/indicator-definitions/miner.yaml) | [FP.CPI.TOTL.ZG](https://api.worldbank.org/v2/indicator/FP.CPI.TOTL.ZG?format=json) | 4750 / 4781
[jsDelivr package resolution](miners/jsdelivr-release/miner.yaml) | [svelte](https://data.jsdelivr.com/v1/package/npm/svelte) | 6250 / 5547
[Transport for London stop finder](miners/london-stops/miner.yaml) | [Waterloo](https://api.tfl.gov.uk/StopPoint/Search/Waterloo?maxResults=5) | 5141 / 5172
[NOAA tide station reference](miners/marine-observations/miner.yaml) | [8518750](https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/8518750.json) | 5938 / 5531
[JPL small body designations](miners/minor-bodies/miner.yaml) | [Ceres](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=Ceres) | 5406 / 6031
[MusicBrainz composer identities](miners/music-metadata/miner.yaml) | [Vivaldi](https://musicbrainz.org/ws/2/artist/?query=Vivaldi&limit=4&fmt=json) | 6844 / 6219
[NASA technical reports](miners/nasa-reports/miner.yaml) | [aerodynamics](https://ntrs.nasa.gov/api/citations/search?q=aerodynamics&page.size=5) | 6578 / 6156
[Kartverket place name registry](miners/norway-places/miner.yaml) | [Trondheim](https://ws.geonorge.no/stedsnavn/v1/navn?sok=Trondheim&treffPerSide=5) | 6156 / 5515
[New York Fed benchmark history](miners/ny-fed/miner.yaml) | [2](https://markets.newyorkfed.org/api/rates/secured/sofr/last/2.json) | 5109 / 5000
[New York street tree census](miners/nyc-trees/miner.yaml) | [10001](https://data.cityofnewyork.us/resource/uvpi-gqnh.json?zipcode=10001&%24limit=5) | 6844 / 5657
[Food product label lookup](miners/open-food/miner.yaml) | [3017620422003](https://world.openfoodfacts.org/api/v2/product/3017620422003.json?fields=product_name,brands,quantity,code) | 5531 / 6407
[Crossref funder registry](miners/open-funders/miner.yaml) | [National Science Foundation](https://api.crossref.org/funders?query=National%20Science%20Foundation&rows=4) | 7157 / 5562
[OpenReview forum metadata](miners/openreview-papers/miner.yaml) | [transformer](https://api2.openreview.net/notes/search?term=transformer&limit=4) | 5078 / 6219
[International boundary data](miners/osm-boundaries/miner.yaml) | [CAN](https://www.geoboundaries.org/api/current/gbOpen/CAN/ADM1/) | 5750 / 5265
[Photon place search](miners/osm-place/miner.yaml) | [Brisbane](https://photon.komoot.io/api/?q=Brisbane&limit=4) | 5844 / 5735
[OSF preprint records](miners/preprints-osf/miner.yaml) | [learning](https://api.osf.io/v2/preprints/?filter%5Btitle%5D=learning&page%5Bsize%5D=4) | 6328 / 6922
[Country public holidays](miners/public-holidays/miner.yaml) | [CA](https://date.nager.at/api/v3/NextPublicHolidays/CA) | 5563 / 5266
[OpenAlex publisher registry](miners/publisher-directory/miner.yaml) | [Springer](https://api.openalex.org/publishers?search=Springer&per_page=4) | 5157 / 4984
[PyPI project metadata](miners/python-distribution/miner.yaml) | [tomli](https://pypi.org/pypi/tomli/json) | 5219 / 4922
[EMSC earthquake catalogue](miners/quake-research/miner.yaml) | [5](https://www.seismicportal.eu/fdsnws/event/1/query?format=json&minmag=5&limit=5) | 6359 / 5812
[CRAN package metadata](miners/r-cran/miner.yaml) | [ggplot2](https://crandb.r-pkg.org/ggplot2) | 5422 / 5125
[Datamuse vocabulary suggestions](miners/related-terms/miner.yaml) | [ocean](https://api.datamuse.com/words?ml=ocean&max=6) | 6296 / 4937
[Zenodo research deposits](miners/research-archive/miner.yaml) | [photogrammetry](https://zenodo.org/api/records?q=photogrammetry&size=4) | 8422 / 6766
[Rail stations in France](miners/station-lookup/miner.yaml) | [LYON](https://data.sncf.com/api/explore/v2.1/catalog/datasets/liste-des-gares/records?refine=commune%3ALYON&limit=5) | 6250 / 5797
[Swiss station index](miners/swiss-stations/miner.yaml) | [Zurich](https://transport.opendata.ch/v1/locations?query=Zurich&type=station) | 6969 / 5578
[TimeAPI time zone check](miners/time-zones/miner.yaml) | [Europe/Paris](https://timeapi.io/api/time/current/zone?timeZone=Europe%2FParis) | 15844 / 11860
[US Treasury debt history](miners/treasury-data/miner.yaml) | [2024-04-15](https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/debt_to_penny?filter=record_date:eq:2024-04-15&page%5Bsize%5D=1) | 5281 / 4984
[UK postcode geography](miners/uk-postcodes/miner.yaml) | [SW1A1AA](https://api.postcodes.io/postcodes/SW1A1AA) | 5407 / 5078
[Research organisation registry](miners/university-index/miner.yaml) | [ETH Zurich](https://api.ror.org/v2/organizations?query=ETH%20Zurich) | 6343 / 6266
[GeoNames reference via Zippopotam](miners/us-zip/miner.yaml) | [10001](https://api.zippopotam.us/us/10001) | 5328 / 5031
[W3C recommendations](miners/w3c-spec/miner.yaml) | [css-grid-1](https://api.w3.org/specifications/css-grid-1) | 5078 / 5047
[USGS gauge metadata](miners/water-gauges/miner.yaml) | [01646500](https://api.waterdata.usgs.gov/ogcapi/v0/collections/monitoring-locations/items/USGS-01646500?f=json) | 5688 / 5656
[Wikidata entity resolution](miners/wikidata-terms/miner.yaml) | [Mercury](https://www.wikidata.org/w/api.php?action=wbsearchentities&search=Mercury&language=en&format=json&limit=5) | 5313 / 5234
[World Wide Web Consortium groups](miners/working-groups/miner.yaml) | [css](https://api.w3.org/groups/wg/css) | 4937 / 4922
[World Bank population series](miners/world-population/miner.yaml) | [JPN](https://api.worldbank.org/v2/country/JPN/indicator/SP.POP.TOTL?format=json&per_page=8) | 4781 / 4750

### WEATHER_CHECK_TEMPERATURE (1)

Service | First example | Latency (ms)
---|---|---:
[City weather report](miners/city-celsius/miner.yaml) | [Lisbon](https://wttr.in/Lisbon?format=j1) | 6156 / 7375

### WEB_SEARCH_GENERAL (44)

Service | First example | Latency (ms)
---|---|---:
[Arch Linux official repositories](miners/arch-packages/miner.yaml) | [inkscape](https://archlinux.org/packages/search/json/?q=inkscape) | 5953 / 7203
[Canadian open government data](miners/canada-datasets/miner.yaml) | [forestry](https://open.canada.ca/data/api/3/action/package_search?q=forestry&rows=4) | 6344 / 6281
[Art Institute of Chicago collection](miners/chicago-art/miner.yaml) | [Monet](https://api.artic.edu/api/v1/artworks/search?q=Monet&limit=5&fields=id,title,artist_display,date_display) | 6203 / 5156
[Wikimedia Commons file search](miners/commons-assets/miner.yaml) | [viaduct](https://commons.wikimedia.org/w/rest.php/v1/search/page?q=viaduct&limit=5) | 5406 / 5422
[Packagist PHP project search](miners/composer-index/miner.yaml) | [monolog](https://packagist.org/search.json?q=monolog&per_page=5) | 6500 / 5156
[Dart and Flutter libraries](miners/dart-pub/miner.yaml) | [animation](https://pub.dev/api/search?q=animation) | 4969 / 4984
[Queensland open data](miners/data-queensland/miner.yaml) | [marine](https://www.data.qld.gov.au/api/3/action/package_search?q=marine&rows=4) | 5500 / 5312
[Public container repositories](miners/docker-packages/miner.yaml) | [redis](https://hub.docker.com/v2/search/repositories/?query=redis&page_size=4) | 5000 / 5047
[Hex package directory](miners/elixir-index/miner.yaml) | [ecto](https://hex.pm/api/packages?search=ecto&sort=downloads) | 6219 / 6047
[Wikipedia article matching](miners/encyclopedia/miner.yaml) | [suspension bridge](https://en.wikipedia.org/w/rest.php/v1/search/page?q=suspension%20bridge&limit=5) | 5343 / 5360
[European Union datasets](miners/eu-open/miner.yaml) | [tourism](https://data.europa.eu/api/hub/search/search?q=tourism&filter=dataset&limit=4) | 5969 / 5938
[Victoria and Albert collection](miners/fashion-index/miner.yaml) | [tapestry](https://api.vam.ac.uk/v2/objects/search?q=tapestry&page_size=4) | 6469 / 7406
[Firefox add-on catalogue](miners/firefox-addons/miner.yaml) | [calendar](https://addons.mozilla.org/api/v5/addons/search/?q=calendar&page_size=4&lang=en-US) | 5141 / 5125
[French public data catalogue](miners/france-datasets/miner.yaml) | [transport](https://www.data.gouv.fr/api/1/datasets/?q=transport&page_size=4) | 7344 / 6703
[Godot asset library](miners/gd-assets/miner.yaml) | [camera](https://godotengine.org/asset-library/api/asset?filter=camera&max_results=4) | 5781 / 5672
[Berlin public data directory](miners/german-cities/miner.yaml) | [Verkehr](https://datenregister.berlin.de/api/3/action/package_search?q=Verkehr&rows=4) | 6593 / 6484
[GitHub project discovery](miners/github-projects/miner.yaml) | [matplotlib](https://api.github.com/search/repositories?q=matplotlib&per_page=4) | 5282 / 5188
[GitLab public projects](miners/gitlab-projects/miner.yaml) | [inkscape](https://gitlab.com/api/v4/projects?search=inkscape&simple=true&per_page=5) | 6907 / 5375
[Humanitarian data catalogue](miners/hdx-environment/miner.yaml) | [rainfall](https://data.humdata.org/api/3/action/package_search?q=rainfall&rows=4) | 6422 / 5734
[Hugging Face model registry](miners/hface-models/miner.yaml) | [sentence-transformers](https://huggingface.co/api/models?search=sentence-transformers&limit=5&sort=downloads) | 5000 / 4906
[Irish government data](miners/irish-open/miner.yaml) | [forestry](https://data.gov.ie/api/3/action/package_search?q=forestry&rows=4) | 6844 / 6172
[Italian public data](miners/italy-open/miner.yaml) | [trasporti](https://www.dati.gov.it/opendata/api/3/action/package_search?q=trasporti&rows=4) | 9625 / 6687
[cdnjs asset directory](miners/js-cdn/miner.yaml) | [d3](https://api.cdnjs.com/libraries?search=d3&limit=5) | 5515 / 5281
[Library of Congress subjects](miners/language-catalog/miner.yaml) | [Cartography](https://id.loc.gov/authorities/subjects/suggest2/?q=Cartography&count=5) | 6032 / 5078
[LibriVox catalogue](miners/librivox-books/miner.yaml) | [Odyssey](https://librivox.org/api/feed/audiobooks?title=Odyssey&format=json&limit=4) | 6438 / 5437
[MDN documentation search](miners/mdn-web/miner.yaml) | [canvas](https://developer.mozilla.org/api/v1/search?q=canvas&locale=en-US&size=5) | 5234 / 5188
[Modrinth community projects](miners/modrinth-projects/miner.yaml) | [sodium](https://api.modrinth.com/v2/search?query=sodium&limit=4) | 4953 / 4875
[Microsoft Learn reference search](miners/ms-learn/miner.yaml) | [dotnet](https://learn.microsoft.com/api/search?search=dotnet&locale=en-us&%24top=5) | 6438 / 5563
[NASA media library](miners/nasa-library/miner.yaml) | [Cassini](https://images-api.nasa.gov/search?q=Cassini&media_type=image&page_size=4) | 4953 / 4953
[npm package search](miners/npm-search/miner.yaml) | [lit](https://registry.npmjs.org/-/v1/search?text=lit&size=5) | 5453 / 5500
[New South Wales government data](miners/nsw-records/miner.yaml) | [road](https://data.nsw.gov.au/data/api/3/action/package_search?q=road&rows=4) | 5281 / 5672
[NuGet package directory](miners/nuget-index/miner.yaml) | [NUnit](https://azuresearch-usnc.nuget.org/query?q=NUnit&take=4&prerelease=false) | 7391 / 5828
[NOAA marine data index](miners/ocean-datasets/miner.yaml) | [salinity](https://coastwatch.pfeg.noaa.gov/erddap/search/index.json?page=1&itemsPerPage=5&searchFor=salinity) | 8047 / 6797
[Openverse image references](miners/open-images/miner.yaml) | [viaduct](https://api.openverse.org/v1/images/?q=viaduct&page_size=4) | 5797 / 5859
[Open VSX editor extensions](miners/openvsx-tools/miner.yaml) | [latex](https://open-vsx.org/api/-/search?query=latex&size=5) | 5203 / 5047
[iTunes podcast directory](miners/podcast-catalog/miner.yaml) | [geography](https://itunes.apple.com/search?term=geography&entity=podcast&limit=4) | 5188 / 5063
[RubyGems package search](miners/ruby-gems/miner.yaml) | [puma](https://rubygems.org/api/v1/search.json?query=puma) | 7828 / 5625
[Rust package catalog](miners/rust-crates/miner.yaml) | [csv](https://crates.io/api/v1/crates?q=csv&per_page=5) | 5563 / 5109
[Scottish public sector data](miners/scotland-catalog/miner.yaml) | [buildings](https://www.opendata.nhs.scot/api/3/action/package_search?q=buildings&rows=4) | 6578 / 6890
[Socrata municipal datasets](miners/socrata-catalog/miner.yaml) | [parking](https://api.us.socrata.com/api/catalog/v1?q=parking&limit=5) | 6406 / 6531
[Stack Overflow question search](miners/stack-questions/miner.yaml) | [pandas](https://api.stackexchange.com/2.3/search?site=stackoverflow&intitle=pandas&pagesize=5&sort=votes) | 5141 / 5172
[Swiss open data catalog](miners/swiss-datasets/miner.yaml) | [transport](https://ckan.opendata.swiss/api/3/action/package_search?q=transport&rows=4) | 7313 / 5984
[UK open data records](miners/uk-datasets/miner.yaml) | [water](https://ckan.publishing.service.gov.uk/api/3/action/package_search?q=water&rows=4) | 6328 / 5922
[Wikibooks textbook search](miners/wikibooks-guides/miner.yaml) | [calculus](https://en.wikibooks.org/w/rest.php/v1/search/page?q=calculus&limit=5) | 5312 / 5219
