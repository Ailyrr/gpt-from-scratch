# Building Tokenizers

### What are tokenizers
Systems in machine learning and especially LLM models cannot work with words (strings) directly. We need a layer that translates words, text into numbers.

### A mapping between numbers and text
At it's core, tokenization maps pieces of text to numbers. With a tokenizer we allow the given text to be readable by the model, and subsequently we can translate the answer given by the model back into human-readable text.
```
Text -> Token IDs -> Model -> Text
```

### Tokens and Vocabulary
The ``text <-> number`` mapping does not map one character to a number nor does it map an entire word or sentence.
```
"Hello world! -> ["Hello", " ", "world", "!"] -> [1542, 11, 643, 2]
```
>We need to find a good middle ground where we can preserve efficiency, having to pass a word multiple times into the model to predict each next character is inefficient but passing each word makes us lose flexibility. 

# Building the core tokenizer
We'll start by building the `simple-tokenizer.py` that turns text into token IDs and tokenIDs back into text. 
We'll use `The Verdict` dataset from [here](https://raw.githubusercontent.com/rasbt/LLMs-from-scratch/main/ch02/01_main-chapter-code/the-verdict.txt)
