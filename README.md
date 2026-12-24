# Evaluating and Optimizing LLM Outputs
---
A Data Driven framework for validating, evaluating, and improving LLM-Generated outputs through iterative prompt Engineering.

### Goals
- develop a reusable framework that can be applied to a plethora of situations where LLM outputs need to be analyzed to improve prompts. 
- Use Data Science techniques applied to improve the Reliability of LLMs in practical business workflows 

### Project Outline
The initial application of this project will be on customer support ticket classification and information extraction. My initial project structure should follow something like this: 
- Find dataset which contains customer support interactions and their classifications
- Define a reliable output structure
- Clean and standardize data
- Generate initial prompt
- Use LLM based inference to gather further information from the input data and evaluate its correctness
- Iteratively adjust the prompt with the purpose of improving the accuracy of the output data. 


### Potential Datasets
- [Hugging Face Bitext synthetic Data](https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset)
- [City of Tempe Customer Service Archives](https://catalog.data.gov/dataset/2-02-customer-service-detail-archived)
- [City of Seattle City Customer Service](https://cos-data.seattle.gov/City-Administration/Customer-Service-Requests/5ngg-rpne/about_data)


