# Lossy SWAP entanglement certification

**How many measurements does it take to certify that all qubits belong to one entangled system when detectors miss some results?**

A source repeatedly prepares the same unknown state. Each shot compares two copies at every site. Each local SWAP sign is recorded independently with probability 
# Lossy SWAP entanglement certification

**How many measurements does it take to certify that all qubits belong to one entangled system when detectors miss some results?**

A source repeatedly prepares the same unknown state. Each shot compares two copies at every site. Each local SWAP sign is recorded independently with probability r`$, and the observer knows which signs are missing. We want a test that certifies a typical Haar-random pure state and rarely certifies a biseparable state.

**Removing the promise that the source is pure doubles the exponential rate of the shot count.** The apparatus stays the same. What changes is the set of states that could fool the test.

For even 
# Lossy SWAP entanglement certification

**How many measurements does it take to certify that all qubits belong to one entangled system when detectors miss some results?**

A source repeatedly prepares the same unknown state. Each shot compares two copies at every site. Each local SWAP sign is recorded independently with probability «r`$, and the observer knows which signs are missing. We want a test that certifies a typical Haar-random pure state and rarely certifies a biseparable state.

**Removing the promise that the source is pure doubles the exponential rate of the shot count.** The apparatus stays the same. What changes is the set of states that could fool the test.

For even n`$ tending to infinity, fixed 
# Lossy SWAP entanglement certification

**How many measurements does it take to certify that all qubits belong to one entangled system when detectors miss some results?**

A source repeatedly prepares the same unknown state. Each shot compares two copies at every site. Each local SWAP sign is recorded independently with probability «r`$, and the observer knows which signs are missing. We want a test that certifies a typical Haar-random pure state and rarely certifies a biseparable state.

**Removing the promise that the source is pure doubles the exponential rate of the shot count.** The apparatus stays the same. What changes is the set of states that could fool the test.

For even «n`$ tending to infinity, fixed 1/3\lt r\lt1`$ and fixed false-positive and miss probabilities strictly between zero and one half, put 
# Lossy SWAP entanglement certification

**How many measurements does it take to certify that all qubits belong to one entangled system when detectors miss some results?**

A source repeatedly prepares the same unknown state. Each shot compares two copies at every site. Each local SWAP sign is recorded independently with probability «r`$, and the observer knows which signs are missing. We want a test that certifies a typical Haar-random pure state and rarely certifies a biseparable state.

**Removing the promise that the source is pure doubles the exponential rate of the shot count.** The apparatus stays the same. What changes is the set of states that could fool the test.

For even «n`$ tending to infinity, fixed «1/3\lt r\lt1`$ and fixed false-positive and miss probabilities strictly between zero and one half, put B=4/(1+3r)`$.

| States protected against false certification | Two-copy shots | Hard example |
|---|---|---|
| Every pure state factoring across some cut | 
# Lossy SWAP entanglement certification

**How many measurements does it take to certify that all qubits belong to one entangled system when detectors miss some results?**

A source repeatedly prepares the same unknown state. Each shot compares two copies at every site. Each local SWAP sign is recorded independently with probability «r`$, and the observer knows which signs are missing. We want a test that certifies a typical Haar-random pure state and rarely certifies a biseparable state.

**Removing the promise that the source is pure doubles the exponential rate of the shot count.** The apparatus stays the same. What changes is the set of states that could fool the test.

For even «n`$ tending to infinity, fixed «1/3\lt r\lt1`$ and fixed false-positive and miss probabilities strictly between zero and one half, put «B=4/(1+3r)`$.

| States protected against false certification | Two-copy shots | Hard example |
|---|---|---|
| Every pure state factoring across some cut | (1+o(1))\,n\ln(2)\,B^{n/2}`$ | Two pure blocks of equal size, with the cut hidden |
| All mixtures of such states, even across different cuts | 
# Lossy SWAP entanglement certification

**How many measurements does it take to certify that all qubits belong to one entangled system when detectors miss some results?**

A source repeatedly prepares the same unknown state. Each shot compares two copies at every site. Each local SWAP sign is recorded independently with probability «r`$, and the observer knows which signs are missing. We want a test that certifies a typical Haar-random pure state and rarely certifies a biseparable state.

**Removing the promise that the source is pure doubles the exponential rate of the shot count.** The apparatus stays the same. What changes is the set of states that could fool the test.

For even «n`$ tending to infinity, fixed «1/3\lt r\lt1`$ and fixed false-positive and miss probabilities strictly between zero and one half, put «B=4/(1+3r)`$.

| States protected against false certification | Two-copy shots | Hard example |
|---|---|---|
| Every pure state factoring across some cut | «(1+o(1))\,n\ln(2)\,B^{n/2}`$ | Two pure blocks of equal size, with the cut hidden |
| All mixtures of such states, even across different cuts | \Theta(B^n)`$ | One hidden maximally mixed qubit beside a pure block |

The [theorem](science/model.md) gives the leading constant in the second row. At 80% retention, adding two qubits multiplies the asymptotic shot count by about 1.18 with purity guaranteed and 1.38 without it.

## How incomplete shots help

For each candidate group, multiply its available signs and insert a factor of one half for every missing sign. For example, 
# Lossy SWAP entanglement certification

**How many measurements does it take to certify that all qubits belong to one entangled system when detectors miss some results?**

A source repeatedly prepares the same unknown state. Each shot compares two copies at every site. Each local SWAP sign is recorded independently with probability «r`$, and the observer knows which signs are missing. We want a test that certifies a typical Haar-random pure state and rarely certifies a biseparable state.

**Removing the promise that the source is pure doubles the exponential rate of the shot count.** The apparatus stays the same. What changes is the set of states that could fool the test.

For even «n`$ tending to infinity, fixed «1/3\lt r\lt1`$ and fixed false-positive and miss probabilities strictly between zero and one half, put «B=4/(1+3r)`$.

| States protected against false certification | Two-copy shots | Hard example |
|---|---|---|
| Every pure state factoring across some cut | «(1+o(1))\,n\ln(2)\,B^{n/2}`$ | Two pure blocks of equal size, with the cut hidden |
| All mixtures of such states, even across different cuts | «\Theta(B^n)`$ | One hidden maximally mixed qubit beside a pure block |

The [theorem](science/model.md) gives the leading constant in the second row. At 80% retention, adding two qubits multiplies the asymptotic shot count by about 1.18 with purity guaranteed and 1.38 without it.

## How incomplete shots help

For each candidate group, multiply its available signs and insert a factor of one half for every missing sign. For example, (+1,\,?,\,-1,\,?)`$ contributes 
# Lossy SWAP entanglement certification

**How many measurements does it take to certify that all qubits belong to one entangled system when detectors miss some results?**

A source repeatedly prepares the same unknown state. Each shot compares two copies at every site. Each local SWAP sign is recorded independently with probability «r`$, and the observer knows which signs are missing. We want a test that certifies a typical Haar-random pure state and rarely certifies a biseparable state.

**Removing the promise that the source is pure doubles the exponential rate of the shot count.** The apparatus stays the same. What changes is the set of states that could fool the test.

For even «n`$ tending to infinity, fixed «1/3\lt r\lt1`$ and fixed false-positive and miss probabilities strictly between zero and one half, put «B=4/(1+3r)`$.

| States protected against false certification | Two-copy shots | Hard example |
|---|---|---|
| Every pure state factoring across some cut | «(1+o(1))\,n\ln(2)\,B^{n/2}`$ | Two pure blocks of equal size, with the cut hidden |
| All mixtures of such states, even across different cuts | «\Theta(B^n)`$ | One hidden maximally mixed qubit beside a pure block |

The [theorem](science/model.md) gives the leading constant in the second row. At 80% retention, adding two qubits multiplies the asymptotic shot count by about 1.18 with purity guaranteed and 1.38 without it.

## How incomplete shots help

For each candidate group, multiply its available signs and insert a factor of one half for every missing sign. For example, «(+1,\,?,\,-1,\,?)`$ contributes -1/4`$ on those four sites. The test with a purity promise looks for a partition into two unusually pure blocks. The test without it also checks for smaller correlations and uses a statistic on the whole register.

The source draws its target state once. The guarantee of low false certification is uniform over the specified class. Power averages over the Haar draw. The result concerns classical records of these local measurements. It allows exponential classical search over cuts and charges every attempted pair, including fully erased shots.

## Read and reproduce

- Start with the [scientific route](science/README.md) or go directly to [record statistics](science/records.md).
- Compare the [pure-state cutoff](science/pure.md) with the [mixed-state test](science/mixed.md) and the [hidden-site lower bound](science/isolated.md).
- Follow the [30 milestones](learning/MILESTONES.md) and the [guided introduction](learning/BRIDGE.md).
- See [prior work](references/RELATED_WORK.md), the [bibliography](references/references.bib) and the [guide for retrieval](llms.txt).
- Run the [finite checks](verification/README.md) to reproduce small examples and test the identities independently.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
