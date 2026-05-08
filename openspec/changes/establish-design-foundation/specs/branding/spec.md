# Spec: Design Foundation - Branding

## ADDED Requirements

### Requirement: Branding
The app MUST display the client's identity.

#### Scenario: Sidebar Logo
Given the file `assets/growing branca.png` (or root)
When the sidebar renders
Then display the image with `st.image(..., use_column_width=True)`.
And remove any previous "PyVip System" text headers.
