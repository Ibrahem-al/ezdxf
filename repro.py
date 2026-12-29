"""Run with the output PNG path. Requires ezdxf, Pillow and PyMuPDF."""
import math
import sys

import ezdxf
from ezdxf import bbox
from ezdxf.addons.drawing import Frontend, RenderContext, layout, pymupdf

doc = ezdxf.new("R2000")
msp = doc.modelspace()
bulge = math.tan(math.radians(30) / 4)
for width in (0, 1):
    line = msp.add_polyline2d([], dxfattribs={"flags": 2, "color": 5})
    for i in range(11):
        angle = math.radians(30 * i)
        x = 30 * width + 10 * math.cos(angle)
        y = 10 * math.sin(angle)
        line.append_formatted_vertices(
            [(x, y, width, width, bulge if i < 10 else 0)],
            "xyseb",
            dxfattribs={"flags": i % 2},
        )

doc.saveas("curve-fit.dxf")
doc = ezdxf.readfile("curve-fit.dxf")
msp = doc.modelspace()
for line in msp.query("POLYLINE"):
    print([tuple(round(c, 3) for c in v) for v in bbox.extents([line])])

backend = pymupdf.PyMuPdfBackend()
Frontend(RenderContext(doc), backend).draw_layout(msp)
page = layout.Page(0, 0, layout.Units.mm, margins=layout.Margins.all(3))
with open(sys.argv[1], "wb") as fp:
    fp.write(backend.get_pixmap_bytes(page, fmt="png", dpi=200))
