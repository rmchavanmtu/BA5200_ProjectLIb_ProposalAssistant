"""Streamlit BA5200 university demonstration. Run: streamlit run app.py"""
import json
import os
import streamlit as st
from src.core import connect,seed,extract,add_document,search,build_draft,validate,approve,word_bytes,audit,ai_assist

st.set_page_config(page_title='BA5200 | Project Library',page_icon='📚',layout='wide')
st.markdown('''<style>.block-container{padding-top:1.6rem;max-width:1180px}div[data-testid="stMetric"]{background:#f1f6fb;padding:12px;border-radius:12px}</style>''',unsafe_allow_html=True)
st.title('📚 AI-Powered Project Library & Proposal Assistant')
st.caption('BA5200 university prototype | Fictional automotive headlight module | Synthetic data only')
con=connect()
if 'draft' not in st.session_state:st.session_state.draft=None
if 'sources' not in st.session_state:st.session_state.sources=[]
with st.sidebar:
    st.header('Navigation')
    page=st.radio('Go to', ['Overview','Project Library','Find Evidence','Build Proposal','Review & Export','Audit Log'])
    st.divider();st.info('Offline evidence-guided mode. No external AI calls, accounts, or API keys required.')
    st.warning('Do not upload confidential or personal data. Local demo has no authentication.')
if page=='Overview':
    st.subheader('Welcome, next-year project team')
    st.write('This app demonstrates how a team can reuse fictional historical project evidence to prepare a source-linked proposal for a car headlight control module.')
    a,b,c=st.columns(3)
    a.metric('Library documents',con.execute('SELECT COUNT(*) FROM documents').fetchone()[0]);b.metric('Workflow stages','4');c.metric('External API calls','0')
    st.markdown('**Start here:** 1. Load sample library → 2. Find evidence → 3. Build proposal → 4. Review and export.')
    if st.button('Load synthetic example library',type='primary'):
        seed(con);st.success('Sample project library loaded. Go to Find Evidence.')
    st.markdown('See `docs/handover/START_HERE.md` in the repository for the complete takeover guide.')
elif page=='Project Library':
    st.subheader('Project Library')
    if st.button('Load / refresh synthetic samples'):seed(con);st.success('Sample records loaded')
    for r in con.execute('SELECT id,title,filename FROM documents ORDER BY title'):
        st.write(f'**{r["title"]}**  · `{r["id"]}` · {r["filename"]}')
    st.divider();st.markdown('#### Add a local demo document')
    uploaded=st.file_uploader('Text, Markdown, PDF, or Word',type=['txt','md','pdf','docx'])
    if uploaded and st.button('Import document'):
        try:
            if uploaded.size>5_000_000:raise ValueError('File exceeds 5 MB demo limit')
            text=extract(uploaded.name,uploaded.getvalue());uid=add_document(con,uploaded.name.rsplit('.',1)[0],text,uploaded.name);st.success('Imported as '+uid)
        except Exception as e:st.error(str(e))
elif page=='Find Evidence':
    st.subheader('Find relevant historical projects')
    q=st.text_input('Search for capabilities',value='headlight lighting CAN fault sensor')
    if st.button('Search library',type='primary'):
        st.session_state.sources=search(con,q)
        audit(con,'search',{'query':q,'matches':[x['id'] for x in st.session_state.sources]})
    if st.session_state.sources:
        for r in st.session_state.sources:
            with st.expander(f'{r["title"]} | {r["id"]} | relevance {r["score"]}',expanded=True):
                st.caption(r['filename']);st.text(r['content'][:1700])
        st.success('Evidence selected for the proposal: '+', '.join(r['id'] for r in st.session_state.sources))
    else:st.info('Search the library. If empty, first load synthetic samples from Overview.')
elif page=='Build Proposal':
    st.subheader('Build a source-linked proposal')
    req=st.text_area('Fictional customer requirements',height=170,value='Control low and high beam headlights.\nSupport automatic headlights using an ambient-light sensor.\nReceive CAN commands and report lamp faults.\nProvide a demonstration and validation report.')
    st.caption('Retrieved evidence: '+(', '.join(s['id'] for s in st.session_state.sources) or 'None selected. Search first.'))
    if st.button('Generate evidence-guided draft',type='primary'):
        try:
            st.session_state.draft=build_draft(req,st.session_state.sources)
            audit(con,'draft_created',{'source_ids':st.session_state.draft['source_ids']})
            st.success('Draft generated. Proceed to Review & Export.')
        except ValueError as e:st.error(str(e))
    st.divider()
    with st.expander('Optional: AI-assisted rewriting (cloud API; not needed for offline demo)'):
        st.caption('Sends only selected synthetic project excerpts and fictional requirements to the OpenAI API. API charges may apply. Never enter confidential data.')
        model=st.text_input('OpenAI model ID',value='gpt-4.1-mini')
        if st.button('Rewrite selected sections with AI',disabled=not bool(st.session_state.draft)):
            try:
                st.session_state.draft=ai_assist(st.session_state.draft,st.session_state.sources,os.getenv('OPENAI_API_KEY',''),model)
                audit(con,'ai_rewrite',{'model':model,'source_ids':st.session_state.draft['source_ids']})
                st.success('AI rewrite complete. Human review is still required.')
            except Exception as e:st.error('AI rewrite unavailable: '+str(e))
    if st.session_state.draft:st.json({'title':st.session_state.draft['title'],'sections':list(st.session_state.draft['sections']),'mode':st.session_state.draft['mode']})
elif page=='Review & Export':
    st.subheader('Human review & export')
    d=st.session_state.draft
    if not d:st.info('Create a proposal in Build Proposal first.')
    else:
        for name in d['sections']:
            d['sections'][name]=st.text_area(name,value=d['sections'][name],height=150,key='section_'+name,disabled=d['approved'])
        available={r['id'] for r in con.execute('SELECT id FROM documents')}
        errors=validate(d,available)
        if errors:st.error('Validation: '+'; '.join(errors))
        else:st.success('Structural and citation-ID checks passed. Factual accuracy still requires human review.')
        if not d['approved']:
            reviewer=st.text_input('Reviewer name')
            confirmed=st.checkbox('I reviewed the draft and its supporting documents; this is a synthetic demonstration.')
            if st.button('Approve reviewed draft',disabled=bool(errors) or not confirmed):
                try:approve(d,reviewer,available);audit(con,'approved',{'reviewer':reviewer,'source_ids':d['source_ids']});st.rerun()
                except ValueError as e:st.error(str(e))
        else:
            st.success('Reviewed by '+d['reviewer']+' at '+d['reviewed_at'])
            st.download_button('Download reviewed Word proposal',word_bytes(d),'BA5200_Headlight_Proposal.docx',mime='application/vnd.openxmlformats-officedocument.wordprocessingml.document')
            if st.button('Start a new draft'):st.session_state.draft=None;st.rerun()
        st.download_button('Download draft JSON (for team handover)',json.dumps(d,indent=2).encode(),'proposal_draft.json',mime='application/json')
else:
    st.subheader('Audit Log')
    st.caption('Local audit records support demonstration only, not a production security audit.')
    for row in con.execute('SELECT event,details,at FROM audit ORDER BY id DESC LIMIT 30'):
        st.write(f'**{row["event"]}** · {row["at"]}');st.code(row['details'],language='json')
