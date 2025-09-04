from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate , load_prompt

load_dotenv()

# model=ChatOpenAI(model='gpt-4',temperature=1.8 , max_completion_tokens=10)
model = ChatOpenAI(
    model='gpt-4',
    temperature=0.2,               
    max_completion_tokens=300,     
    
)

st.header('Research Tool')

#Dropdown
paper_input=st.selectbox("select Research paper name",["Attention Is All you Need", "BERT: Pre-training of Deep Bidirectional Transformers","GPT-3 : Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"])

style_input=st.selectbox("Select Explanation Style ", ["Beginner-Friendly","Technical","code-Orianted","Mathmatical"])

length_input = st.selectbox("Select Explanation Length", ["Short (1-2 paragraph)","Medium(3-5 paragraph)", "Long (detailed explanation)"])



# # template
# template = PromptTemplate( 

#     input_variables = ['paper_input', 'style_input','length_input'],
    
#     template="""

# Please summarize the research paper titled "{paper_input}" with the following specifications:

# Explanation Style: {style_input}  
# Explanation Length: {length_input}  

# 1. Mathematical Details: 
#    - Include relevant mathematical concepts using simple, intuitive code snippets where applicable.

# 2. Analogies:  
#    - Use relatable analogies to simplify complex ideas.

# If certain information is not available in the paper, respond with:  
# "Insufficient information available" instead of guessing.
# """
# )

template=load_prompt('template.json')

# Fill the placeholder
prompt=template.invoke({
    'paper_input': paper_input,
    'style_input': style_input,
    'length_input':length_input
})


if st.button('Summarize'):
    result=model.invoke(prompt)
    st.write(result.content)
   

# user_input=st.text_input("Enter your prompt")

# if st.button('summarize'):
#     result=model.invoke(user_input)
#     st.write(result.content)
