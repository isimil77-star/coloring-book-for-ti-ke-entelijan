# Ti Kè Entelijan: Little Intelligent Hearts

A children's coloring book starring Lovelie and Jojo, in two editions: Kreyòl with English, and English only.

The finished PDFs and the full-size artwork are for sale, so they are not in this repository.

## What's here

| Folder | Contents |
|---|---|
| `books/` | Store listing pictures and a cover preview. The finished PDFs go here too, but git ignores them. |
| `shop/` | Shopify product description and launch posts |
| `scripts/` | The code that builds every PDF and listing picture |

## Rebuilding the books

You need the artwork in `scripts/img/`, plus Python (Pillow, numpy, pypdf, img2pdf), Node with Playwright, and Poppler.
Run these from inside `scripts/`, in this order:

| Command | Makes |
|---|---|
| `python3 build.py` | First 19-page home edition |
| `python3 kdp.py` | Kreyòl and English paperback, 8.5 x 11 in |
| `python3 en.py` | English paperback, 8.5 x 11 in, and the English printable |
| `python3 dl.py` | Kreyòl and English Shopify download, with its listing pictures |
| `python3 enl.py` | English listing pictures |
| `python3 six.py` | English paperback, 6 x 9 in |
| `python3 final_6x9.py` | **The 6 x 9 files to upload to Amazon KDP**, in `books/English/6x9/FINAL/` |

The illustrations were created with the help of AI. The lettering uses the Baloo 2 font; its license is in `scripts/fonts/`.
