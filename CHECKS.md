# Source checks on 26 December 2026

The two test paths answer different questions. The replay uses a real example parameter and reads a specific response field. The Anjoman sandbox picks its own test input from the YAML. It can accept an HTTP error. The [validation reference](https://anjoman.ai/docs/miners/validation-api) describes that behavior.

* All 129 configurations have two successful [direct examples](examples.json). These are source checks with known inputs. A real question may not match an index's coverage.
* Anjoman returned HTTP 200 for 70 of the 129 paths. This is a transport check only. One of the 70, er-krona, conflicts with active registration 6638 and is excluded from the candidate shortlist.
* The initial run checked eight paths individually and the other 121 through [14 diagnostic manifests](preflight/index.json). The tables below preserve that run. Each manifest groups requests for testing only.
* The [standalone follow-up](#standalone-follow-up) checked 109 candidate YAML files individually. The dashboard marked all 109 ready to register. Of these, 69 returned HTTP 200. The other 40 rejected the guessed input but returned the requested field in a separate live replay with a third input. Registration and scoring are separate steps.

## Reproduce

Start with [the demo](README.md#two-minute-demo). Run the command in each row to reach the same upstream with the first recorded parameter set. For the second set, append --second. Each URL and identifier can be checked in examples.json. For the sandbox, choose Validate endpoints on the [Anjoman miner form](https://anjoman.ai/dashboard/earn) with the corresponding raw YAML and SHA-256. Leave Requires API key off. No registration is needed for a probe.

## HTTP 200, with the known conflict removed

Service | HTTP | Probe | Direct check
---|---:|---|---
[Arch Linux official repositories](miners/arch-packages/miner.yaml) | 200 | [group-01.yaml](preflight/group-01.yaml) | `python check.py arch-packages`
[Bitso USD market](miners/bitso-book/miner.yaml) | 200 | [group-01.yaml](preflight/group-01.yaml) | `python check.py bitso-book`
[Open Library book editions](miners/books-shelf/miner.yaml) | 200 | [group-01.yaml](preflight/group-01.yaml) | `python check.py books-shelf`
[Canadian open government data](miners/canada-datasets/miner.yaml) | 200 | [group-02.yaml](preflight/group-02.yaml) | `python check.py canada-datasets`
[Bank of Canada USD CAD](miners/canada-fixing/miner.yaml) | 200 | individual | `python check.py canada-fixing`
[City weather report](miners/city-celsius/miner.yaml) | 200 | [group-02.yaml](preflight/group-02.yaml) | `python check.py city-celsius`
[Cleveland art provenance](miners/cleveland-art/miner.yaml) | 200 | [group-02.yaml](preflight/group-02.yaml) | `python check.py cleveland-art`
[CoinLore asset table](miners/coinlore-ticker/miner.yaml) | 200 | [group-02.yaml](preflight/group-02.yaml) | `python check.py coinlore-ticker`
[Currency API USD CAD daily](miners/daily-cad/miner.yaml) | 200 | individual | `python check.py daily-cad`
[Dart and Flutter libraries](miners/dart-pub/miner.yaml) | 200 | [group-03.yaml](preflight/group-03.yaml) | `python check.py dart-pub`
[Queensland open data](miners/data-queensland/miner.yaml) | 200 | [group-03.yaml](preflight/group-03.yaml) | `python check.py data-queensland`
[Debian source release history](miners/debian-versions/miner.yaml) | 200 | [group-03.yaml](preflight/group-03.yaml) | `python check.py debian-versions`
[Public container repositories](miners/docker-packages/miner.yaml) | 200 | [group-03.yaml](preflight/group-03.yaml) | `python check.py docker-packages`
[Earth resource publications](miners/earth-data-geo/miner.yaml) | 200 | [group-03.yaml](preflight/group-03.yaml) | `python check.py earth-data-geo`
[NASA Earthdata collection search](miners/earth-images/miner.yaml) | 200 | [group-03.yaml](preflight/group-03.yaml) | `python check.py earth-images`
[US college directory](miners/education-directory/miner.yaml) | 200 | [group-03.yaml](preflight/group-03.yaml) | `python check.py education-directory`
[Hex package directory](miners/elixir-index/miner.yaml) | 200 | [group-03.yaml](preflight/group-03.yaml) | `python check.py elixir-index`
[DEV engineering posts](miners/engineering-posts/miner.yaml) | 200 | [group-04.yaml](preflight/group-04.yaml) | `python check.py engineering-posts`
[Canadian weather stations](miners/environment-canada/miner.yaml) | 200 | [group-04.yaml](preflight/group-04.yaml) | `python check.py environment-canada`
[European Union datasets](miners/eu-open/miner.yaml) | 200 | [group-04.yaml](preflight/group-04.yaml) | `python check.py eu-open`
[Eurostat statistical table](miners/eu-statistics/miner.yaml) | 200 | [group-04.yaml](preflight/group-04.yaml) | `python check.py eu-statistics`
[Victoria and Albert collection](miners/fashion-index/miner.yaml) | 200 | [group-04.yaml](preflight/group-04.yaml) | `python check.py fashion-index`
[Federal Register notices](miners/federal-register/miner.yaml) | 200 | [group-04.yaml](preflight/group-04.yaml) | `python check.py federal-register`
[Firefox add-on catalogue](miners/firefox-addons/miner.yaml) | 200 | [group-04.yaml](preflight/group-04.yaml) | `python check.py firefox-addons`
[French public data catalogue](miners/france-datasets/miner.yaml) | 200 | [group-05.yaml](preflight/group-05.yaml) | `python check.py france-datasets`
[Frankfurter dollar euro reference](miners/frankfurter-euro/miner.yaml) | 200 | individual | `python check.py frankfurter-euro`
[France municipality codes](miners/french-communes/miner.yaml) | 200 | [group-05.yaml](preflight/group-05.yaml) | `python check.py french-communes`
[Godot asset library](miners/gd-assets/miner.yaml) | 200 | [group-05.yaml](preflight/group-05.yaml) | `python check.py gd-assets`
[Berlin public data directory](miners/german-cities/miner.yaml) | 200 | [group-05.yaml](preflight/group-05.yaml) | `python check.py german-cities`
[GitLab public projects](miners/gitlab-projects/miner.yaml) | 200 | [group-06.yaml](preflight/group-06.yaml) | `python check.py gitlab-projects`
[GLEIF legal entity register](miners/gov-lei/miner.yaml) | 200 | [group-06.yaml](preflight/group-06.yaml) | `python check.py gov-lei`
[HAL French research archive](miners/hal-reports/miner.yaml) | 200 | [group-06.yaml](preflight/group-06.yaml) | `python check.py hal-reports`
[Humanitarian data catalogue](miners/hdx-environment/miner.yaml) | 200 | [group-06.yaml](preflight/group-06.yaml) | `python check.py hdx-environment`
[Hugging Face dataset registry](miners/hface-datasets/miner.yaml) | 200 | [group-06.yaml](preflight/group-06.yaml) | `python check.py hface-datasets`
[Hugging Face model registry](miners/hface-models/miner.yaml) | 200 | [group-14.yaml](preflight/group-14.yaml) | `python check.py hface-models`
[Hacker News stories](miners/hn-stories/miner.yaml) | 200 | [group-06.yaml](preflight/group-06.yaml) | `python check.py hn-stories`
[IETF standards tracker](miners/ietf-docs/miner.yaml) | 200 | [group-06.yaml](preflight/group-06.yaml) | `python check.py ietf-docs`
[IMF DataMapper country series](miners/imf-economy/miner.yaml) | 200 | [group-07.yaml](preflight/group-07.yaml) | `python check.py imf-economy`
[World Bank development indicators](miners/indicator-definitions/miner.yaml) | 200 | [group-07.yaml](preflight/group-07.yaml) | `python check.py indicator-definitions`
[Irish government data](miners/irish-open/miner.yaml) | 200 | [group-07.yaml](preflight/group-07.yaml) | `python check.py irish-open`
[Italian public data](miners/italy-open/miner.yaml) | 200 | [group-07.yaml](preflight/group-07.yaml) | `python check.py italy-open`
[cdnjs asset directory](miners/js-cdn/miner.yaml) | 200 | [group-07.yaml](preflight/group-07.yaml) | `python check.py js-cdn`
[Kraken USD last trade](miners/kraken-book/miner.yaml) | 200 | [group-07.yaml](preflight/group-07.yaml) | `python check.py kraken-book`
[LibriVox catalogue](miners/librivox-books/miner.yaml) | 200 | [group-07.yaml](preflight/group-07.yaml) | `python check.py librivox-books`
[Modrinth community projects](miners/modrinth-projects/miner.yaml) | 200 | [group-08.yaml](preflight/group-08.yaml) | `python check.py modrinth-projects`
[NASA technical reports](miners/nasa-reports/miner.yaml) | 200 | [group-09.yaml](preflight/group-09.yaml) | `python check.py nasa-reports`
[Norwegian register of enterprises](miners/norway-register/miner.yaml) | 200 | [group-09.yaml](preflight/group-09.yaml) | `python check.py norway-register`
[New South Wales government data](miners/nsw-records/miner.yaml) | 200 | [group-09.yaml](preflight/group-09.yaml) | `python check.py nsw-records`
[NuGet package directory](miners/nuget-index/miner.yaml) | 200 | [group-09.yaml](preflight/group-09.yaml) | `python check.py nuget-index`
[New York street tree census](miners/nyc-trees/miner.yaml) | 200 | [group-09.yaml](preflight/group-09.yaml) | `python check.py nyc-trees`
[Food product label lookup](miners/open-food/miner.yaml) | 200 | [group-10.yaml](preflight/group-10.yaml) | `python check.py open-food`
[Crossref funder registry](miners/open-funders/miner.yaml) | 200 | [group-10.yaml](preflight/group-10.yaml) | `python check.py open-funders`
[Openverse image references](miners/open-images/miner.yaml) | 200 | [group-10.yaml](preflight/group-10.yaml) | `python check.py open-images`
[Open VSX editor extensions](miners/openvsx-tools/miner.yaml) | 200 | [group-10.yaml](preflight/group-10.yaml) | `python check.py openvsx-tools`
[iTunes podcast directory](miners/podcast-catalog/miner.yaml) | 200 | [group-10.yaml](preflight/group-10.yaml) | `python check.py podcast-catalog`
[OSF preprint records](miners/preprints-osf/miner.yaml) | 200 | [group-11.yaml](preflight/group-11.yaml) | `python check.py preprints-osf`
[Datamuse vocabulary suggestions](miners/related-terms/miner.yaml) | 200 | [group-11.yaml](preflight/group-11.yaml) | `python check.py related-terms`
[Zenodo research deposits](miners/research-archive/miner.yaml) | 200 | [group-11.yaml](preflight/group-11.yaml) | `python check.py research-archive`
[Scottish public sector data](miners/scotland-catalog/miner.yaml) | 200 | [group-12.yaml](preflight/group-12.yaml) | `python check.py scotland-catalog`
[Socrata municipal datasets](miners/socrata-catalog/miner.yaml) | 200 | [group-12.yaml](preflight/group-12.yaml) | `python check.py socrata-catalog`
[Spaceflight news wires](miners/space-news/miner.yaml) | 200 | individual | `python check.py space-news`
[Rail stations in France](miners/station-lookup/miner.yaml) | 200 | [group-12.yaml](preflight/group-12.yaml) | `python check.py station-lookup`
[Swiss station index](miners/swiss-stations/miner.yaml) | 200 | [group-12.yaml](preflight/group-12.yaml) | `python check.py swiss-stations`
[US Treasury debt history](miners/treasury-data/miner.yaml) | 200 | [group-12.yaml](preflight/group-12.yaml) | `python check.py treasury-data`
[UK open data records](miners/uk-datasets/miner.yaml) | 200 | [group-13.yaml](preflight/group-13.yaml) | `python check.py uk-datasets`
[Research organisation registry](miners/university-index/miner.yaml) | 200 | [group-13.yaml](preflight/group-13.yaml) | `python check.py university-index`
[USGS event archive](miners/usgs-quake/miner.yaml) | 200 | [group-13.yaml](preflight/group-13.yaml) | `python check.py usgs-quake`
[VATcomply dollar euro rates](miners/vat-euro/miner.yaml) | 200 | [group-13.yaml](preflight/group-13.yaml) | `python check.py vat-euro`
[World Bank population series](miners/world-population/miner.yaml) | 200 | [group-14.yaml](preflight/group-14.yaml) | `python check.py world-population`

## Conflicting or non-200 result

Service | HTTP | Probe | Direct check
---|---:|---|---
[Aviation Weather Center observations](miners/aviation-observations/miner.yaml) | 400 | [group-01.yaml](preflight/group-01.yaml) | `python check.py aviation-observations`
[National Bank of Poland daily fixings](miners/bank-poland/miner.yaml) | 403 | [group-01.yaml](preflight/group-01.yaml) | `python check.py bank-poland`
[Bitfinex USD ticker](miners/bitfinex-usd/miner.yaml) | 500 | [group-01.yaml](preflight/group-01.yaml) | `python check.py bitfinex-usd`
[Bitstamp USD trades](miners/bitstamp-usd/miner.yaml) | 404 | [group-01.yaml](preflight/group-01.yaml) | `python check.py bitstamp-usd`
[Brazil IBGE municipalities](miners/brasil-places/miner.yaml) | 500 | [group-01.yaml](preflight/group-01.yaml) | `python check.py brasil-places`
[Homebrew formula metadata](miners/brew-formulas/miner.yaml) | 404 | [group-01.yaml](preflight/group-01.yaml) | `python check.py brew-formulas`
[Norway transit geocoder](miners/bus-stops/miner.yaml) | 400 | [group-02.yaml](preflight/group-02.yaml) | `python check.py bus-stops`
[Art Institute of Chicago collection](miners/chicago-art/miner.yaml) | 403 | [group-02.yaml](preflight/group-02.yaml) | `python check.py chicago-art`
[Coinbase dollar spot](miners/coinbase-spot/miner.yaml) | 400 | individual | `python check.py coinbase-spot`
[Wikimedia Commons file search](miners/commons-assets/miner.yaml) | 403 | [group-02.yaml](preflight/group-02.yaml) | `python check.py commons-assets`
[Packagist PHP project search](miners/composer-index/miner.yaml) | 400 | [group-02.yaml](preflight/group-02.yaml) | `python check.py composer-index`
[Conda package catalog](miners/conda-projects/miner.yaml) | 404 | [group-02.yaml](preflight/group-02.yaml) | `python check.py conda-projects`
[English dictionary definitions](miners/dictionary-meanings/miner.yaml) | 403 | [group-03.yaml](preflight/group-03.yaml) | `python check.py dictionary-meanings`
[Wikipedia article matching](miners/encyclopedia/miner.yaml) | 403 | [group-04.yaml](preflight/group-04.yaml) | `python check.py encyclopedia`
[Open ER dollar krona reference](miners/er-krona/miner.yaml) | 200 (occupied) | individual | `python check.py er-krona`
[US government spending agencies](miners/federal-agencies/miner.yaml) | 404 | [group-04.yaml](preflight/group-04.yaml) | `python check.py federal-agencies`
[Flathub desktop packages](miners/flatpak-apps/miner.yaml) | 422 | [group-05.yaml](preflight/group-05.yaml) | `python check.py flatpak-apps`
[French company registry](miners/fr-register/miner.yaml) | 400 | [group-05.yaml](preflight/group-05.yaml) | `python check.py fr-register`
[CoinGecko symbol prices](miners/gecko-symbol/miner.yaml) | 422 | [group-05.yaml](preflight/group-05.yaml) | `python check.py gecko-symbol`
[Gemini dollar quote](miners/gemini-spot/miner.yaml) | 404 | [group-05.yaml](preflight/group-05.yaml) | `python check.py gemini-spot`
[Open-Meteo place resolution](miners/geocoded-places/miner.yaml) | 400 | [group-05.yaml](preflight/group-05.yaml) | `python check.py geocoded-places`
[GitHub project discovery](miners/github-projects/miner.yaml) | 422 | [group-06.yaml](preflight/group-06.yaml) | `python check.py github-projects`
[RFC Editor publication facts](miners/ietf-rfc/miner.yaml) | 404 | [group-06.yaml](preflight/group-06.yaml) | `python check.py ietf-rfc`
[jsDelivr package resolution](miners/jsdelivr-release/miner.yaml) | 404 | [group-07.yaml](preflight/group-07.yaml) | `python check.py jsdelivr-release`
[Library of Congress subjects](miners/language-catalog/miner.yaml) | 404 | [group-07.yaml](preflight/group-07.yaml) | `python check.py language-catalog`
[Transport for London stop finder](miners/london-stops/miner.yaml) | 403 | [group-08.yaml](preflight/group-08.yaml) | `python check.py london-stops`
[NOAA tide station reference](miners/marine-observations/miner.yaml) | 404 | [group-08.yaml](preflight/group-08.yaml) | `python check.py marine-observations`
[MDN documentation search](miners/mdn-web/miner.yaml) | 400 | [group-08.yaml](preflight/group-08.yaml) | `python check.py mdn-web`
[Europe PMC article lookup](miners/med-index/miner.yaml) | 400 | [group-08.yaml](preflight/group-08.yaml) | `python check.py med-index`
[JPL small body designations](miners/minor-bodies/miner.yaml) | 400 | [group-08.yaml](preflight/group-08.yaml) | `python check.py minor-bodies`
[Microsoft Learn reference search](miners/ms-learn/miner.yaml) | 400 | [group-08.yaml](preflight/group-08.yaml) | `python check.py ms-learn`
[MusicBrainz composer identities](miners/music-metadata/miner.yaml) | 503 | [group-08.yaml](preflight/group-08.yaml) | `python check.py music-metadata`
[NASA media library](miners/nasa-library/miner.yaml) | 400 | [group-08.yaml](preflight/group-08.yaml) | `python check.py nasa-library`
[Kartverket place name registry](miners/norway-places/miner.yaml) | 400 | [group-09.yaml](preflight/group-09.yaml) | `python check.py norway-places`
[npm package search](miners/npm-search/miner.yaml) | 400 | [group-09.yaml](preflight/group-09.yaml) | `python check.py npm-search`
[New York Fed benchmark history](miners/ny-fed/miner.yaml) | 500 | [group-09.yaml](preflight/group-09.yaml) | `python check.py ny-fed`
[DOAJ open journal articles](miners/oa-journals/miner.yaml) | 400 | [group-09.yaml](preflight/group-09.yaml) | `python check.py oa-journals`
[NOAA marine data index](miners/ocean-datasets/miner.yaml) | 404 | [group-10.yaml](preflight/group-10.yaml) | `python check.py ocean-datasets`
[OpenReview forum metadata](miners/openreview-papers/miner.yaml) | 403 | [group-10.yaml](preflight/group-10.yaml) | `python check.py openreview-papers`
[International boundary data](miners/osm-boundaries/miner.yaml) | 404 | [group-10.yaml](preflight/group-10.yaml) | `python check.py osm-boundaries`
[Photon place search](miners/osm-place/miner.yaml) | 400 | [group-10.yaml](preflight/group-10.yaml) | `python check.py osm-place`
[CoinPaprika asset metrics](miners/paprika-market/miner.yaml) | 404 | individual | `python check.py paprika-market`
[Country public holidays](miners/public-holidays/miner.yaml) | 500 | [group-11.yaml](preflight/group-11.yaml) | `python check.py public-holidays`
[OpenAlex publisher registry](miners/publisher-directory/miner.yaml) | 429 | [group-11.yaml](preflight/group-11.yaml) | `python check.py publisher-directory`
[PyPI project metadata](miners/python-distribution/miner.yaml) | 404 | [group-11.yaml](preflight/group-11.yaml) | `python check.py python-distribution`
[EMSC earthquake catalogue](miners/quake-research/miner.yaml) | 413 | [group-11.yaml](preflight/group-11.yaml) | `python check.py quake-research`
[CRAN package metadata](miners/r-cran/miner.yaml) | 404 | [group-11.yaml](preflight/group-11.yaml) | `python check.py r-cran`
[RubyGems package search](miners/ruby-gems/miner.yaml) | 400 | [group-11.yaml](preflight/group-11.yaml) | `python check.py ruby-gems`
[Rust package catalog](miners/rust-crates/miner.yaml) | 403 | [group-12.yaml](preflight/group-12.yaml) | `python check.py rust-crates`
[Stack Overflow question search](miners/stack-questions/miner.yaml) | 400 | [group-12.yaml](preflight/group-12.yaml) | `python check.py stack-questions`
[Swiss open data catalog](miners/swiss-datasets/miner.yaml) | 403 | [group-12.yaml](preflight/group-12.yaml) | `python check.py swiss-datasets`
[TimeAPI time zone check](miners/time-zones/miner.yaml) | 400 | [group-12.yaml](preflight/group-12.yaml) | `python check.py time-zones`
[UK postcode geography](miners/uk-postcodes/miner.yaml) | 404 | [group-13.yaml](preflight/group-13.yaml) | `python check.py uk-postcodes`
[GeoNames reference via Zippopotam](miners/us-zip/miner.yaml) | 404 | [group-13.yaml](preflight/group-13.yaml) | `python check.py us-zip`
[W3C recommendations](miners/w3c-spec/miner.yaml) | 404 | [group-13.yaml](preflight/group-13.yaml) | `python check.py w3c-spec`
[USGS gauge metadata](miners/water-gauges/miner.yaml) | 404 | [group-13.yaml](preflight/group-13.yaml) | `python check.py water-gauges`
[Wikibooks textbook search](miners/wikibooks-guides/miner.yaml) | 403 | [group-13.yaml](preflight/group-13.yaml) | `python check.py wikibooks-guides`
[Wikidata entity resolution](miners/wikidata-terms/miner.yaml) | 403 | [group-14.yaml](preflight/group-14.yaml) | `python check.py wikidata-terms`
[World Wide Web Consortium groups](miners/working-groups/miner.yaml) | 404 | [group-14.yaml](preflight/group-14.yaml) | `python check.py working-groups`
[OpenAlex scholarly works](miners/works-lens/miner.yaml) | 429 | individual | `python check.py works-lens`

## Standalone follow-up

On 26 December the 69 entries in the first table each returned HTTP 200 with their own YAML. For the 40 below, the second column shows the standalone sandbox response. The command in the third column uses a different, valid input. All 40 returned HTTP 200 and at least one nonempty target field on this run. Results can vary over time. For example, the RFC lookup returned the title of RFC 9000 and the Seattle tide station lookup returned its station name.

Use the [configuration digest](examples.json) to match each run to the original file. Check the exact result against the source link printed by the command. A nonempty search result alone cannot establish relevance.

Service | Sandbox HTTP | Third live input
---|---:|---
[Aviation Weather Center observations](miners/aviation-observations/miner.yaml) | 400 | `python check.py aviation-observations "KLAX"`
[Bitstamp USD trades](miners/bitstamp-usd/miner.yaml) | 404 | `python check.py bitstamp-usd "ltc"`
[Homebrew formula metadata](miners/brew-formulas/miner.yaml) | 404 | `python check.py brew-formulas "bat"`
[Norway transit geocoder](miners/bus-stops/miner.yaml) | 400 | `python check.py bus-stops "Oslo"`
[Coinbase dollar spot](miners/coinbase-spot/miner.yaml) | 400 | `python check.py coinbase-spot "LTC"`
[Packagist PHP project search](miners/composer-index/miner.yaml) | 400 | `python check.py composer-index "guzzle"`
[Conda package catalog](miners/conda-projects/miner.yaml) | 404 | `python check.py conda-projects "attrs"`
[US government spending agencies](miners/federal-agencies/miner.yaml) | 404 | `python check.py federal-agencies "075"`
[Flathub desktop packages](miners/flatpak-apps/miner.yaml) | 422 | `python check.py flatpak-apps "org.videolan.VLC"`
[French company registry](miners/fr-register/miner.yaml) | 400 | `python check.py fr-register "Airbus"`
[CoinGecko symbol prices](miners/gecko-symbol/miner.yaml) | 422 | `python check.py gecko-symbol "ltc"`
[Gemini dollar quote](miners/gemini-spot/miner.yaml) | 404 | `python check.py gemini-spot "ltc"`
[Open-Meteo place resolution](miners/geocoded-places/miner.yaml) | 400 | `python check.py geocoded-places "Melbourne"`
[GitHub project discovery](miners/github-projects/miner.yaml) | 422 | `python check.py github-projects "numpy"`
[RFC Editor publication facts](miners/ietf-rfc/miner.yaml) | 404 | `python check.py ietf-rfc "rfc9000"`
[jsDelivr package resolution](miners/jsdelivr-release/miner.yaml) | 404 | `python check.py jsdelivr-release "preact"`
[Library of Congress subjects](miners/language-catalog/miner.yaml) | 404 | `python check.py language-catalog "Geometry"`
[NOAA tide station reference](miners/marine-observations/miner.yaml) | 404 | `python check.py marine-observations "9447130"`
[MDN documentation search](miners/mdn-web/miner.yaml) | 400 | `python check.py mdn-web "flexbox"`
[Europe PMC article lookup](miners/med-index/miner.yaml) | 400 | `python check.py med-index "retinal imaging"`
[JPL small body designations](miners/minor-bodies/miner.yaml) | 400 | `python check.py minor-bodies "Pallas"`
[Microsoft Learn reference search](miners/ms-learn/miner.yaml) | 400 | `python check.py ms-learn "azure"`
[NASA media library](miners/nasa-library/miner.yaml) | 400 | `python check.py nasa-library "Voyager"`
[Kartverket place name registry](miners/norway-places/miner.yaml) | 400 | `python check.py norway-places "Stavanger"`
[npm package search](miners/npm-search/miner.yaml) | 400 | `python check.py npm-search "svelte"`
[DOAJ open journal articles](miners/oa-journals/miner.yaml) | 400 | `python check.py oa-journals "astronomy"`
[NOAA marine data index](miners/ocean-datasets/miner.yaml) | 404 | `python check.py ocean-datasets "temperature"`
[International boundary data](miners/osm-boundaries/miner.yaml) | 404 | `python check.py osm-boundaries "NZL"`
[Photon place search](miners/osm-place/miner.yaml) | 400 | `python check.py osm-place "Helsinki"`
[CoinPaprika asset metrics](miners/paprika-market/miner.yaml) | 404 | `python check.py paprika-market "ltc-litecoin"`
[PyPI project metadata](miners/python-distribution/miner.yaml) | 404 | `python check.py python-distribution "six"`
[CRAN package metadata](miners/r-cran/miner.yaml) | 404 | `python check.py r-cran "tidyr"`
[RubyGems package search](miners/ruby-gems/miner.yaml) | 400 | `python check.py ruby-gems "rails"`
[Stack Overflow question search](miners/stack-questions/miner.yaml) | 400 | `python check.py stack-questions "dataframe"`
[TimeAPI time zone check](miners/time-zones/miner.yaml) | 400 | `python check.py time-zones "Asia/Singapore"`
[UK postcode geography](miners/uk-postcodes/miner.yaml) | 404 | `python check.py uk-postcodes "EC1A1BB"`
[GeoNames reference via Zippopotam](miners/us-zip/miner.yaml) | 404 | `python check.py us-zip "60601"`
[W3C recommendations](miners/w3c-spec/miner.yaml) | 404 | `python check.py w3c-spec "webxr"`
[USGS gauge metadata](miners/water-gauges/miner.yaml) | 404 | `python check.py water-gauges "01491000"`
[World Wide Web Consortium groups](miners/working-groups/miner.yaml) | 404 | `python check.py working-groups "html"`
