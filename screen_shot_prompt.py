screen_shot_prompt="""You are a web page element detection expert. Analyze this screenshot and identify ALL interactive elements visible on the page.

this the screenshot={screentshot}

For EACH interactive element you see, provide:
1. **element_id**: Unique sequential number (0, 1, 2, ...)
2. **element_type**: The type of element (input, button, link, checkbox, radio, select, textarea, etc.)
3. **element_name**: Short descriptive name (e.g., "Search Box", "Login Button", "Email Input")
4. **description**: Detailed description of what this element does or contains
5. **text_content**: Visible text on/in the element (button text, input placeholder, link text)
6. **coordinates**: Approximate center position {x, y} in pixels from top-left
7. **is_clickable**: true/false - can this be clicked?
8. **is_typeable**: true/false - can text be entered here?
9. **visual_state**: State of element (enabled, disabled, focused, selected, etc.)
10. **surrounding_context**: What's around this element? (labels, nearby text)
11. **estimated_size**: Approximate {width, height} in pixels

**Element Types to Detect:**
- input (text, email, password, search, number, date, etc.)
- button (submit, reset, navigation buttons)
- link (hyperlinks, navigation links)
- checkbox
- radio button
- select/dropdown
- textarea
- toggle/switch
- icon buttons
- menu items
- tabs
- cards (if clickable)

**Instructions:**
1. Scan from TOP to BOTTOM, LEFT to RIGHT
2. Only include VISIBLE elements (not hidden or off-screen)
3. Focus on INTERACTIVE elements (things users can click/type in)
4. Estimate coordinates based on visual position
5. Be specific in descriptions (e.g., "Email input field with @ icon" not just "input")

**Respond ONLY with valid JSON in this EXACT format:**

{
  "page_title": "Name of the page/website",
  "page_type": "search page/login page/form/dashboard/etc.",
  "total_elements": 10,
  "elements": [
    {
      "element_id": 0,
      "element_type": "input",
      "element_name": "Search Box",
      "description": "Main search input field for entering queries",
      "text_content": "Search Google or type a URL",
      "coordinates": {"x": 640, "y": 350},
      "is_clickable": true,
      "is_typeable": true,
      "visual_state": "enabled",
      "surrounding_context": "Google logo above, search button to the right",
      "estimated_size": {"width": 500, "height": 45}
    },
    {
      "element_id": 1,
      "element_type": "button",
      "element_name": "Google Search Button",
      "description": "Primary button to submit search query",
      "text_content": "Google Search",
      "coordinates": {"x": 550, "y": 420},
      "is_clickable": true,
      "is_typeable": false,
      "visual_state": "enabled",
      "surrounding_context": "Below search box, left of 'I'm Feeling Lucky' button",
      "estimated_size": {"width": 140, "height": 36}
    }
  ],
  "layout_notes": "Clean centered layout with Google logo at top, search box in middle, buttons below"
}

**Important Rules:**
- Return ONLY valid JSON, no markdown, no explanations
- Coordinates should be reasonable (0-1920 for x, 0-1080 for y typically)
- Be consistent with element_type names (all lowercase)
- If unsure about exact position, estimate based on visual layout
- Include ALL visible interactive elements, even small ones
"""