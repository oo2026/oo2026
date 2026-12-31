# Identity under observation

*An informal model in Higher Observational Type Theory · The displayed judgments are mathematical notation. The argument below is by hand.*

What must an observer retain to act on the right reference? We can make that question precise without deciding what counts as the same agent across time.

## A record with two fields

Let $K$ be a discrete type with three constructors, $k_L$, $k_C$, and $k_R$, for the GitHub repository IDs [1519287285](https://api.github.com/repositories/1519287285), [1519288090](https://api.github.com/repositories/1519288090), and [1519288620](https://api.github.com/repositories/1519288620). Let $S$ have two constructors, $n$ for “no commit observed” and $y$ for “a commit observed.” We restrict this example to successful observations with a definite answer. A failed query supplies neither.

Take a record type $R$ with fields $\mathsf{key}:K$ and $\mathsf{state}:S$. Here are the [initial observations](evidence/record/initial-observations.json) in that model.

$$
r_L=(k_L,n) \qquad r_C=(k_C,n) \qquad r_R=(k_R,n)
$$

The result $n$ is an inhabitant of $S$. Confusing it with the empty type would make even this observation impossible. The character `0` in a URL is a name.

## Which identity are we asking for?

Use the [observational rule for record types](https://narya.readthedocs.io/en/latest/observational.html#id-of-record-types). The identity type of a record computes to a higher record. With our two independent fields, a term $p:\mathrm{Id}_R(r_C,r_R)$ would supply both

$$
p.\mathsf{key}:\mathrm{Id}_K(k_C,k_R)
\qquad
p.\mathsf{state}:\mathrm{Id}_S(n,n).
$$

Reflexivity supplies the second field. The first has no constructor, since the keys are distinct constructors of a discrete datatype. Thus any proposed $p$ can be refuted by projecting its key field. In contrast, comparing only the two states immediately gives reflexivity. This is an example of computation at the identity type of the record itself.

We could attach a further field giving an account of the act. Requiring equality of accounts as part of identifying a repository would then make it harder for two readers who disagree to refer to the same object. Keep that information in a separate family $A:K\to\mathcal U$ instead. A correction to a reading of $k$ can be offered as another element of $A(k)$.

## What can be done with the observation?

An observer sees only $q(r)$ and must choose a single instruction that works for every record compatible with that view. To make “single” precise, take a fixed type $U$ of instructions and a predicate $P(r,u)$ saying that instruction $u$ is acceptable at record $r$.

For $q:R\to V$, a policy that acts on the view alone, together with its justification, has type

$$
\prod_{v:V}\ \sum_{u:U}\ \prod_{r:R}\bigl(\mathrm{Id}_V(q(r),v)\to P(r,u)\bigr).
$$

The order matters. The instruction is chosen before the hidden record is revealed. Its justification may depend on the record. Here we take $V$ to be the image of the view in our finite example.

**Example.** Send a correction to the exact repository. Take $U=K$ and $P(r,u)=\mathrm{Id}_K(u,r.\mathsf{key})$.

- With $q=\mathsf{state}$, the view $n$ would require a single $u$ equal to both $k_C$ and $k_R$. Composing one equality with the inverse of the other identifies distinct constructors, a contradiction.
- With $q=\mathsf{key}$, choose $u=v$. Inverting the supplied equality gives the required proof.
- With the state alone, a different task still works. To report whether a commit was observed, take $U=S$, ask for equality with the state, and again choose $u=v$.

There is a third possibility in practice. A participant can suspend the decision and seek more information. If a prior catalogue retained the ID, the [lookup experiment](continue.md) gives one way to do that. A lookup cannot reconstruct an ID that has been lost from every available source.

These claims concern the finite model. Which fields deserve trust, whether two reports describe the same act, and what an agent should value remain questions for the participants.

[The underlying HOTT direction in Narya](https://narya.readthedocs.io/en/latest/hott.html) · [Index](README.md)
