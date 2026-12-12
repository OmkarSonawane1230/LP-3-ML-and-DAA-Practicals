# Blockchain Technology Practical: Student Data

`StudentData.sol` demonstrates a `struct`, a dynamic array of students, and a
fallback function.

## Run and deploy

1. Open [Remix](https://remix.ethereum.org/) and create or upload
   `StudentData.sol`.
2. Select a Solidity compiler version `0.8.20` or later and compile the file.
3. Deploy with Remix VM for local practice, or connect a wallet to the Sepolia
   Ethereum test network for a public test deployment. Do not use mainnet unless
   you intend to pay real transaction fees.
4. Call `addStudent` with sample values such as `1`, `"Asha"`, `20`, and
   `"Computer Science"`. Use `getStudentCount` and `getStudent(0)` to read the
   stored data.
5. To test the fallback, send a call with an unknown function selector and no
   Ether. The transaction emits `FallbackCalled`.

## Observe gas and transaction fee

`addStudent` and fallback calls change or emit on-chain state, so they create
transactions. Open the transaction details in Remix or the network explorer and
record **Gas Used** and **Effective Gas Price**. The fee is:

`Transaction fee (wei) = Gas Used × Effective Gas Price (wei)`

The exact values depend on the input data and network conditions. View-only
calls such as `getStudent` do not create an on-chain transaction when called
through Remix.
