"""Count the first possible frozen one-quantum levels in units of pi/L."""
from collections import Counter
from itertools import product
import json


def levels(radius):
    counts = {"full":Counter(),"neutral":Counter()}
    for twice_shift in (0,1):
        for x,y in product(range(-radius,radius+1),repeat=2):
            if max(abs(x),abs(y))<2:continue
            for charge in (-1,0,1):
                squared = (2*x+charge*twice_shift)**2 + (2*y)**2
                counts["full"][squared] += 2
                if charge == 0:counts["neutral"][squared] += 2
    return {sector:(min(row),row[min(row)]) for sector,row in counts.items()}


if __name__ == "__main__":
    data=levels(3)
    assert data==levels(5)=={"full":(9,4),"neutral":(16,16)}
    # All modes outside radius 3 cost at least 7*pi/L; a two-quantum state costs at least 6*pi/L.
    print(json.dumps(data))
