import numpy as np
import pandas as pd


def generate_trend(length=168, noise_level=0.2):
    """
    Generate a time series with an increasing or decreasing trend.
    """

    direction = np.random.choice([-1, 1])
    slope = np.random.uniform(0.02, 0.1)

    time = np.arange(length)

    trend = direction * slope * time

    noise = np.random.normal(0, noise_level, length)

    values = trend + noise

    return values



def generate_cycle(length=168, noise_level=0.2):
    """
    Generate a time series with a repeating cyclical pattern.
    """

    time = np.arange(length)

    amplitude = np.random.uniform(1, 5)
    period = np.random.choice([12, 24, 48])

    cycle = amplitude * np.sin(2 * np.pi * time / period)

    noise = np.random.normal(0, noise_level, length)

    values = cycle + noise

    return values

def generate_spikes(length=168, noise_level=0.2):
    """
    Generate a time series with occasional sudden spikes.
    """

    values = np.random.normal(0, noise_level, length)

    num_spikes = np.random.randint(2, 6)

    spike_positions = np.random.choice(
        length, num_spikes, replace=False
    )

    for position in spike_positions:
        magnitude = np.random.uniform(3, 8)
        direction = np.random.choice([-1, 1])

        values[position] += direction * magnitude

    return values

def generate_level_shift(length=168, noise_level=0.2):
    """
    Generate a time series with a sudden change in its baseline.
    """

    values = np.random.normal(0, noise_level, length)

    shift_point = np.random.randint(40, 120)

    shift_amount = np.random.uniform(2, 5)
    direction = np.random.choice([-1, 1])

    values[shift_point:] += direction * shift_amount

    return values

def generate_noise(length=168, noise_level=1.0):
    """
    Generate a time series containing random noise.
    """

    values = np.random.normal(0, noise_level, length)

    return values

def generate_dataset(samples_per_pattern=200, length=168):
    """
    Generate a labelled dataset containing all five patterns.
    """

    generators = {
        "trend": generate_trend,
        "cycle": generate_cycle,
        "spikes": generate_spikes,
        "level_shift": generate_level_shift,
        "noise": generate_noise
    }

    records = []
    sample_id = 0

    for pattern, generator in generators.items():

        for _ in range(samples_per_pattern):

            values = generator(length=length)

            for timestep, value in enumerate(values):

                records.append({
                    "sample_id": sample_id,
                    "pattern": pattern,
                    "timestep": timestep,
                    "value": value
                })

            sample_id += 1

    return pd.DataFrame(records)


if __name__ == "__main__":

    np.random.seed(42)

    dataset = generate_dataset()

    print(dataset.head())

    print("\nSamples per pattern:")
    print(dataset.groupby("pattern")["sample_id"].nunique())

    print("\nDataset shape:", dataset.shape)

    dataset.to_csv(
        "backend/data/synthetic_dataset.csv",
        index=False
    )

    print("\nDataset saved successfully!")

'''if __name__ == "__main__":
    trend_sample = generate_trend()
    cycle_sample = generate_cycle()

    print("Trend sample:", trend_sample[:10])
    print("Cycle sample:", cycle_sample[:10])

    print("\nTrend length:", len(trend_sample))
    print("Cycle length:", len(cycle_sample))

    spike_sample = generate_spikes()
    print("Spike sample:", spike_sample[:20])
    print("Spike length:", len(spike_sample))

    shift_sample = generate_level_shift()
    print("Level shift sample:", shift_sample[:20])
    print("Level shift length:", len(shift_sample))

    noise_sample = generate_noise()
    print("Noise sample:", noise_sample[:20])
    print("Noise length:", len(noise_sample))'''