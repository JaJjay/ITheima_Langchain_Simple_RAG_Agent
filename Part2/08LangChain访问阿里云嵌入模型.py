from langchain_community.embeddings import DashScopeEmbeddings

"""
Embeddings Models嵌入模型的特点：将字符串作为输入，返回一个浮点数的列表（向量）。
在NLP中，Embedding的作用就是将数据进行文本向量化。
"""

# 创建模型对象 不传model默认用的是 text-embeddings-v1
model = DashScopeEmbeddings()

# 不用invoke stream
# embed_query、embed_documents
print(model.embed_query("我喜欢你"))
print(model.embed_documents(["我喜欢你", "我稀饭你", "晚上吃啥"]))
