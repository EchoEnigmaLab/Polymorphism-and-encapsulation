def polygon_area(coords):

    n = len(coords)  
    area = 0

    for i in range(n):
        x1, y1 = coords[i]
        x2, y2 = coords[(i + 1) % n] 
        area += (x1 * y2) - (x2 * y1)

    return abs(area) / 2
if __name__ == "__main__":
    polygon = [(2, 1), (4, 5), (7, 8), (3, 7), (1, 4)]

    print("Polygon vertices:", polygon)
    print("Area of polygon:", polygon_area(polygon))