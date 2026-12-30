"""Camera FOV, ground footprint and GSD for aerial mapping."""
import math
from dataclasses import dataclass

@dataclass
class Camera:
    name: str; sensor_w_mm: float; sensor_h_mm: float; focal_mm: float
    img_w: int; img_h: int
    def fov(self, sensor): return 2*math.degrees(math.atan(sensor/(2*self.focal_mm)))
    @property
    def hfov(self): return self.fov(self.sensor_w_mm)
    @property
    def vfov(self): return self.fov(self.sensor_h_mm)

def footprint(cam, alt_m):
    w=2*alt_m*math.tan(math.radians(cam.hfov/2))
    h=2*alt_m*math.tan(math.radians(cam.vfov/2))
    return w,h

def main():
    cams=[Camera("1-inch 20MP",13.2,8.8,8.8,5472,3648),
          Camera("4/3 20MP",17.3,13.0,12.0,5280,3956),
          Camera("APS-C 24MP",23.5,15.6,16.0,6000,4000)]
    print("DroneLab Camera FOV & Ground Coverage Calculator"); print("="*70)
    for cam in cams:
        print(f"\n{cam.name}: HFOV {cam.hfov:.1f}° VFOV {cam.vfov:.1f}°")
        for alt in (30,60,100,120):
            w,h=footprint(cam,alt); gsd=w/cam.img_w*100
            print(f"  {alt:>3} m AGL -> footprint {w:6.1f} x {h:5.1f} m | GSD {gsd:.2f} cm/px "
                  f"| area {w*h/10000:.2f} ha/photo")
    cam=cams[0]; w,h=footprint(cam,80)
    front,side=0.75,0.65
    print(f"\nMapping plan @80 m, 75%/65% overlap: line spacing {w*(1-side):.1f} m, "
          f"photo interval {h*(1-front):.1f} m")
    area_ha=10; eff=w*(1-side)*h*(1-front)
    print(f"Photos for {area_ha} ha: ~{math.ceil(area_ha*10000/eff)}")

if __name__ == "__main__":
    main()
