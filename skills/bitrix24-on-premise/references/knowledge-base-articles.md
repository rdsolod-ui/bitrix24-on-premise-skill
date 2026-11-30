# Knowledge base articles

First identify the editor. The built-in Bitrix24 knowledge base and a Marketplace wiki can expose different commands, article links, storage and permissions. Read the target portal's author guide and inspect the actual folder, editor and publication controls. A documentation MCP describes APIs. It cannot establish that an installed application provides an article API.

## Write for the employee doing the work

- Put a searchable action and an identifying code, when one exists, in the title. Open with the trigger, the person who acts and the result the recipient can check. For each step give the action, the control or record involved and the expected outcome.
- Use second-level headings for stages, short numbered lists for ordered actions and a small table for roles or decisions. In a long article use the editor's contents panel. Check that headings survive import. Use a disclosure for optional background only when the actual editor supports it.
- Use bold for a button label, a decision threshold or an exception that changes the next action. Keep mandatory stop conditions visible. Use meaningful labels and text in addition to color. Check lists and tables in reading view.
- Add relevant search terms in the separate **Tags** field for every article. Reuse the portal's vocabulary, select or create each tag, then reopen and verify the selected chips. Hashtags in body text do not populate this field. If the editor lacks article tags, record the limitation.
- Capture the actual UI for a step that is difficult to find. Crop to the relevant controls, retain enough context to orient the reader, and obscure unrelated people, identifiers, links containing credentials and account details. Point to one control with an arrow, outline or numbered marker. Caption the action and its visible result. Provide alt text where available.
- For a long conceptual article, a generated illustration can explain a sequence or relationship. Use an original neutral brief without private screenshots or production data. Label the image as an illustration. Use a real screenshot for factual interface details. Upload media to the approved internal store and reopen to check rendering and reader access.
- Describe what to do when a check fails, who receives the exception, and what permits work to resume. Preserve approved wording, conditions, names and edition when adapting an existing controlled document.

## Save, approve and publish

1. Search for the code and title before creation, check the folder path and inspect any existing draft. After a timeout, look up the same object before retrying.
2. Save the article in the editor. Record its stable link or ID, edition and destination. Reopen the saved object, check the beginning and end, headings, meaningful emphasis, tags, illustrations and links. For a full-text transfer, compare the normalized contents with the source.
3. Follow the installation's approval mechanism, if applicable. Match the decision to the exact article and edition. A disabled publish button means the current session cannot perform that action. Keep the draft and identify the required role or decision. Applying a status to another system does not release the article.
4. After authorized publication, reopen ordinary reading view, verify the published status, the containing folder and the actual edition. When the task includes employee access, check under the intended reader permissions and report which role was tested.

The local CLI can inspect a DOCX or Markdown source and the proposed tags before transfer. It reports a digest and external link counts. The editor and the receiving identity determine the actual portal state.

Public Bitrix24 documentation for the native editor: [interface and capabilities](https://helpdesk.bitrix24.ru/open/29021358/) and [article formatting](https://helpdesk.bitrix24.ru/open/28991716/).
