---
url: https://generativehistory.substack.com/p/gpt-62-astra-solves-a-historical
author: "[[Mark Humphries]]"
---

> With only minimal prompting, GPT-6.2 Astra was able to autonomously identify the creator of an anonymous 1808 sketchbook held at [Yale’s Beinecke Library](https://beinecke.library.yale.edu/). It did so extremely quickly (in just 22 minutes), using [[publicly available]] primary and secondary sources. To do so, [[discoverability|it discovered]] a little known source in a paper archive, predicted that it would prove its hypothesis if examined and, in the end, it did. Not only that, but this new source turns out to be a major find on its own that will be of significant interest to both Canadian and fur trade historians. While it’s a narrow example, it’s representative of the historical research process as a whole and a sign of things to come.

 Something that caught my attention is this statement: "it would be unlikely that a human could replicate what it did." Not sure what Humphries is trying to communicate by "replicate," but I can assume that he's referring not to the reproducibility of the finding, but to the speed to solve a problem of that complexity. This is a bit more evident later when he says: GPT-6.2 Astra "is a quirky but highly capable model, especially well suited to long-running, open-ended tasks that might take hours or days to complete." He remarks on the reliability and consistency of the model, particularly when it works with predictive but not deterministic data sources, for instance, the extraction and calculation of 18th-Century monetary units. 

Humpries evaluated the model against a less predictable task: identifying the author of an anonymous sketchbook depicting an 1808 journey from Montreal to Fort Williams and back. This is a publicly available digitization on the Beinecke Library website, and the manuscript itself is a surviving source, but it's an outlier in the documentary records. Basically, the challenge lies in the lack of context or similarities to make an assumption about the manuscript's possible author. 

The actual technique is not clear, but it seems like Humphries used a minimally prompted zero-shot query with the images (or a link to them; it's not clear), which included this: 

> _“identify the artist who painted these images…For context, they are in the Yale Beinecke Rare Book Room. I found them when researching an article I wrote on the authorship of Alexander Henry's Travels and Adventures. I have wondered if they might be connected to with Kendall or Berczy but have not pursued either lead. Determine who likely painted these images.”_

Later, he added an article he had previously written on "Kendall and Henry" to the context window. He also set GPT-6.2 Astra to work at the "Ultra" effort level in goal mode, a feature of the ChatGPT desktop app (specifically ChatGPT Work) designed for extended, autonomous reasoning. The model response was: “Louis-Guy-Charles-Guillaume de Rohan-Chabot, vicomte de Chabot (1780–1875), probably made the travel drawings.” 

Humphries validated the output by requesting manuscript copies from libraries and archives (more details in the blog post) and proved that the model's output was correct. Humphries celebrated the model's speed in finding the answer (22 minutes), although verifying the result took more than a few minutes[^1]. In all fairness, even with the context Humphries provided, browsing, reading, and selecting possible candidates would take too much time for a human researcher, and their findings wouldn't be 100% verified. 

The only disappointing aspect of Humphries' findings is this assessment:

> How did GPT-6.2 Astra reach its conclusion so quickly? We can’t know for sure because the models are black boxes, but its sequence of reasoning trace summaries and tool calls suggests that it approached the problem very much as a human historian might—but that it could also harness capabilities that most of us simply do not have.

And this is not a satisfactory conclusion. Even if the model's black box is well understood and accepted as a core characteristic of AI models, there are techniques that could be implemented to prompt the model to show its work. For instance, leaving breadcrumbs of sources, caching the reasoning when possible, saving a summary of the reasoning process, counting steps, etc. My issue is that if the model is already a black box, we are just running it in another [[black box within a black box|black box]] when leveraging these processes in proprietary, closed software such as ChatGPT Work. However, to be fair to this tool, it's possible to review the reasoning traces and find the high-level outputs used during the ReAct process.

Humphries’s conclusions are quite enthusiastic about the future of using LLMs in historical research. Comparisons with mathematical findings may be unfair, especially when Anthropic and similar companies employ mathematicians but not a single historian. Another interesting absence is any mention of tools such as web search and visual recognition, or other types of MCPs or similar, integrated into products like ChatGPT Work to autonomously retrieve data directly from web sources. 

---
[^1]: This is addressed by the author in [[The Implications of Fast History#^017293]]
