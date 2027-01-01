from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_community.tools import ShellTool

#DuckDuckGo Search

search_tool = DuckDuckGoSearchRun()

results = search_tool.invoke('top news in india today in English')

# print(results)

#WikipediaQueryRun
api_wrapper = WikipediaAPIWrapper(
    top_k_results=2,
    doc_content_chars_max=2000
)

wiki_tool = WikipediaQueryRun(
    api_wrapper=api_wrapper
)

# results = wiki_tool.invoke("Artificial Intelligence")
# print(results)

#Shell tool

shell_tool = ShellTool()

results = shell_tool.invoke('dir')

print(results)