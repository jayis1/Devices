import random
from statistics import mean

def main():
    rng=random.Random(23)
    empty=[rng.gauss(0,8) for _ in range(500)]
    loaded=[rng.gauss(850,120) for _ in range(500)]
    threshold=250
    tp=sum(x>threshold for x in loaded); fp=sum(x>threshold for x in empty)
    print(f"synthetic-only threshold_g={threshold} empty_mean={mean(empty):.1f} loaded_mean={mean(loaded):.1f} tp={tp}/500 fp={fp}/500")
if __name__=='__main__': main()
