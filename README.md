![bloom-filter-learning](https://socialify.git.ci/UnMars/bloom-filter-learning/image?language=1&name=1&owner=1&theme=Light)
# Bloom Filter Learning Project

A hands-on project to understand, implement, and experiment with **Bloom Filters**, a space-efficient probabilistic data structure for membership testing.

> 📖 **Want to learn more about Bloom Filters?** Check out my detailed article: [Understanding Bloom Filters](https://guillaumeroboam.vercel.app/projects/bloom-filter)

## What's this about?

I was curious about how big companies like Google and Facebook handle millions of database queries efficiently. Turns out, they use Bloom Filters as a "pre-check" before hitting the database. So I decided to build one myself and see how it works!

This project simulates a real-world scenario where we use a Bloom Filter to reduce database access by ~98%.

## The Dataset

I'm using a real dataset of Reddit usernames from [Kaggle](https://www.kaggle.com/datasets/colinmorris/reddit-usernames/code) - 25+ million usernames! The script automatically downloads it for you.

## Let's get started!

### What you need

- Python 3.8+
- Internet connection (to grab the dataset)

### Installation

```bash
# Clone my repo
git clone https://github.com/UnMars/bloom-filter-learning
cd bloom-filter-learning

# Install the dependencies
pip install -r requirements.txt
```

**Note**: The dataset gets downloaded automatically on first run and cached locally.

### Run it!

```bash
python main.py
```

## What happens in the experiment?

I simulate a realistic scenario:

1. **Build the filter**: Create a Bloom Filter with 1M Reddit usernames
2. **Simulate traffic**: Generate 100K queries (only 1% are real users)
3. **Compare performance**: See the difference between checking the database every time vs using the Bloom Filter first

### My experiment settings

- **Sample size**: 1,000,000 users
- **Queries**: 100,000 simulated requests
- **Target false positive rate**: 1%
- **Real positive rate**: 1%
- **DB latency**: 8ms
- **Bloom Filter cost**: 0.01ms

## Results

The Bloom Filter typically gives us:

- **98% fewer database hits** (only check DB when Bloom Filter says "might exist")
- **47x faster average response time** (from 8ms to 0.17ms per query)
- **Tiny memory footprint** (just 1.14 MB for 1M users)

## How does a Bloom Filter work?

Think of it as a smart "maybe" checker:

- ✅ **Never lies about negatives** (if it says "doesn't exist", it's 100% true)
- ❌ **Sometimes lies about positives** (might say "exists" when it doesn't)
- 💾 **Uses almost no memory** (just a few bits per element)
- ⚡ **Super fast** (constant time O(k) for both add and lookup)

### The algorithm

1. **Adding an element**: Calculate k different hash values and set those bits to 1
2. **Checking an element**: Calculate the same k hash values and see if ALL bits are 1

## Want to tweak the experiment?

Check out `src/config.py` to play with the parameters:

```python
SAMPLE_SIZE = 1_000_000              # How many users to test with
TARGET_FALSE_POSITIVE_RATE = 0.01   # Target false positive rate
QUERIES = 100_000                    # Number of queries to simulate
POSITIVE_RATE = 0.01                 # What % of queries are real users
DATABASE_LATENCY_MS = 8.0           # How slow your DB is
```

## The visualization

The script generates a chart showing the performance difference:

![Bloom Filter Performance](public/bloom/bloom_performance.png)

## What I learned

This project taught me about:

- **Probabilistic data structures**
- **Database optimization**
- **Hash functions**
- **Performance simulation**
- **Data visualization**

## Useful resources

- [My detailed Bloom Filter article](https://guillaumeroboam.vercel.app/projects/bloom-filter)
- [Bloom Filter on Wikipedia](https://en.wikipedia.org/wiki/Bloom_filter)
- [Reddit Usernames Dataset](https://www.kaggle.com/datasets/colinmorris/reddit-usernames/code)
- [Probabilistic Data Structures](https://en.wikipedia.org/wiki/Probabilistic_data_structure)

## License

This is for educational purposes. The Reddit dataset is under CC0 license.

---

_Project created for learning Bloom Filters and their practical application in database optimization._
