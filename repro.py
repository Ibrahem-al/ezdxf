"""Usage: python repro.py out.png  (needs ezdxf, Pillow, PyMuPDF)"""
import sys
import ezdxf
from ezdxf import bbox
from ezdxf.addons.drawing import Frontend, RenderContext, layout, pymupdf
from ezdxf.render import R12Spline

doc = ezdxf.new("R12", setup=True)
msp = doc.modelspace()
R12Spline([(0, 0), (5, 10), (10, 0), (15, 10)], degree=3, closed=False).render(msp)
R12Spline([(20, 0), (30, 0), (30, 10), (20, 10)], degree=3, closed=True).render(msp)
doc.saveas("spline_fit_polylines.dxf")

doc = ezdxf.readfile("spline_fit_polylines.dxf")
msp = doc.modelspace()
for pline in msp.query("POLYLINE"):
    lines = list(pline.virtual_entities())
    print("closed:", pline.is_closed, "| exploded LINEs:", len(lines), "|", bbox.extents([pline]))

backend = pymupdf.PyMuPdfBackend()
Frontend(RenderContext(doc), backend).draw_layout(msp)
page = layout.Page(160, 60, layout.Units.mm, margins=layout.Margins.all(4))
with open(sys.argv[1], "wb") as fp:
    fp.write(backend.get_pixmap_bytes(page, fmt="png", dpi=150))
