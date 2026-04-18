

Here are the main NLP terminologies used in this project, explained in simple presentation-friendly language.

NLP
NLP stands for Natural Language Processing. It is a branch of AI that helps computers read, understand, and analyze human language. In this project, NLP is used to process legal text and find useful information from contracts.

Document Parsing
Parsing means extracting readable text from uploaded files such as PDF, DOCX, and TXT. Before any analysis happens, the system must convert the document into plain text.

Text Preprocessing
Text preprocessing means cleaning and organizing raw text before analysis. This can include removing extra spaces, splitting text into sections, and preparing it for clause detection and summarization.

Tokenization
Tokenization is the process of breaking text into smaller units such as words, phrases, or sentences. It helps the system analyze language piece by piece.

Example:
“Either party may terminate this Agreement”
can be split into tokens like:
“Either”, “party”, “may”, “terminate”, “this”, “Agreement”

Sentence Segmentation
Sentence segmentation means dividing a document into individual sentences. This is useful for summarization, obligation detection, and risk detection.

Clause Detection
Clause detection means identifying specific legal sections in a contract, such as indemnity, termination, liability, and confidentiality. In this project, the system checks text sections for legal keywords and patterns to find those clauses.

Keyword Matching
Keyword matching is a rule-based NLP technique where the system looks for important words or phrases such as:

indemnify
terminate
liability
governing law
confidential
If those terms appear in a section, the system can classify that section as a specific clause.

Rule-Based NLP
Rule-based NLP uses predefined patterns, logic, and keywords instead of only relying on machine learning. This project mainly uses a rule-based or hybrid approach because it is lightweight, interpretable, and easier to run locally.

Hybrid NLP Approach
A hybrid approach combines rule-based logic with optional machine learning or transformer-based methods. In this project:

rule-based logic is used by default
transformer-based summarization can be added optionally
Named Entity Recognition (NER)
NER is the task of finding important real-world entities in text. In legal documents, this includes:

party names
dates
money amounts
organization names
Example:
“Acme Analytics Inc shall pay $10,000 on January 15, 2026”
Entities are:

Organization: Acme Analytics Inc
Amount: $10,000
Date: January 15, 2026
Summarization
Summarization means generating a shorter version of a long document while preserving the important meaning.

This project uses:

Short summary or TL;DR
Detailed structured summary
Extractive Summarization
Extractive summarization creates a summary by selecting important sentences directly from the original text. This is the default method used here because it is lightweight and works well without large models.

Abstractive Summarization
Abstractive summarization generates a new summary in its own words, similar to how a human would summarize. Transformer models such as T5 or BART are examples of abstractive summarization models. This project supports that as an optional extension.

Transformer Model
A transformer is a modern deep learning architecture used in NLP. It is very powerful for tasks like classification, summarization, and question answering. In this project, transformer support is optional for advanced summarization.

Confidence Score
A confidence score tells how strongly the system believes a detected clause belongs to a category. For example, if a section contains many keywords related to confidentiality, the confidence score for that clause will be higher.

Classification
Classification means assigning a label to a text segment. In this project, classification is used to decide whether a section belongs to:

Indemnity
Termination
Liability
Confidentiality
Governing Law
Payment Terms
Risk Analysis
Risk analysis is the process of identifying dangerous or one-sided legal wording in the document. In NLP terms, this is a pattern detection task that checks for risky phrases such as:

unlimited liability
sole discretion
penalty
any and all losses
Obligation Extraction
Obligation extraction means identifying statements that describe what a party must do. The system checks for legal cues such as:

shall
must
required to
agrees to
These phrases usually indicate responsibilities or duties in contracts.

Pattern Matching
Pattern matching means identifying text that follows a known language pattern. This project uses pattern matching for:

clause detection
obligation extraction
risk phrase identification
entity extraction
Legal NLP
Legal NLP means applying NLP techniques specifically to legal documents. Legal text is more formal, longer, and more complex than regular text, so domain-specific methods are often needed.

Corpus / Dataset
A corpus is a collection of documents used for training or evaluation. In legal NLP, datasets like CUAD and LEDGAR are often used to train or test models for legal clause classification.

CUAD
CUAD stands for Contract Understanding Atticus Dataset. It is a legal dataset containing labeled contract clauses. It can be used to train models for clause extraction and contract analysis.

LEDGAR
LEDGAR is another legal dataset used for contract clause classification. It contains contract provisions labeled into legal categories.

Why these NLP concepts matter in this project
All these concepts work together:

Parsing gets the text
Preprocessing organizes it
Tokenization and sentence splitting break it down
Clause detection classifies