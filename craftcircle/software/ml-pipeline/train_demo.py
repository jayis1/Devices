"""Synthetic demonstration only; no workshop data or validated predictive model."""
def baseline(events, window=10):
    return len(events) < window
if __name__ == '__main__':
    sample = list(range(3))
    print({'synthetic_events': len(sample), 'low_stock_flag': baseline(sample)})
