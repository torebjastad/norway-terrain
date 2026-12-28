# norway-terrain

Heights, lakes and shores of mainland Norway and the land round it, in small squares, for [Moldepanoramaet](https://torebjastad.github.io/MoldeThreeJS/). Served from `https://torebjastad.github.io/norway-terrain/<release>/`.

## What is here
- **Releases:** each has one file, `terrain.tar`, with all the squares and their list, `index.json`. The data are never in the repository's own history.
- **Pages:** when a release is published, `.github/workflows/pages.yml` unpacks it, checks every square against the list and publishes it. The two newest releases stay online, so that a page still open from before an update finds its squares.

## The squares
| Folder | Between points | Points in a square |
| :--- | :--- | :--- |
| `band/` | 25 m | 512 × 512 |
| `mid/` | 50 m | 512 × 512 |
| `far/` | 125 m | 256 × 256 |

`<i>_<j>.bin` is the square from `i` to `i + 1` squares east and `j` to `j + 1` squares north of Molde (62.73616° N, 7.18297° E), in an azimuthal equidistant projection round that point. It holds the length of the heights (4 bytes, little-endian), the heights in steps of 0.25 m (each predicted from its neighbours, what is left arithmetic-coded), then the water (gzip). `index.json` has, for every square, the first six hex digits of its SHA-256 and its highest point.

## Sources and terms
The squares are a database made in part from OpenStreetMap and are offered under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Name the sources when you use them:
- Heights, lakes and shores in Norway: © [Kartverket](https://www.kartverket.no/en/api-and-data/terms-of-use), CC BY 4.0 (Nasjonal høydemodell, N50 Kartdata). Changed: resampled, shores fitted, lakes laid level.
- Land and water beyond the border: © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors, Overture Maps Foundation, ODbL.
- Heights beyond the border: [Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) on AWS and [their sources](https://github.com/tilezen/joerd/blob/master/docs/attribution.md).

Not for navigation, and no guarantee that anything is right.
