import re

def tap_bounds(driver, bounds: str):
    nums = list(map(int, re.findall(r"\d+", bounds)))
    x1, y1, x2, y2 = nums
    x = (x1 + x2) // 2
    y = (y1 + y2) // 2
    driver.tap([(x, y)])