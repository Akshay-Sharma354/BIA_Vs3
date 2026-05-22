# BIA_Vs3: E-commerce Customer Support Assistant

## Project Description
This is a Capstone Project for building an intelligent Customer Support Assistant. It uses Retrieval-Augmented Generation (RAG) to answer customer queries based on company policies and product information.

## Project Structure
- `/data`: Contains the knowledge base (FAQ.md, Policies.md, Products.json).
- `/src`: Contains the "brain" of the agent (the code logic).

## How it works
1. The Agent receives a customer query.
2. It looks into the `/data` folder to find relevant information.
3. It generates a response based on that data.