import streamlit as st
import os
from openai import OpenAI
from datetime import datetime
import json

st.set_page_config(
    page_title="Melony",
    page_icon="💘",
    menu_items={
        "Get Help": "https://www.baidu.com",
        "About": 'Melony'
    }
)

st.title("Melony")
st.logo('./resources/logo.png')

client = OpenAI(api_key=os.environ.get("DEEPSEEK_API_KEY"),base_url="https://api.deepseek.com")

# 保存会话信息
def save_session():
    if st.session_state.current_session:
        session_data = {
                "nick_name": st.session_state.nick_name,
                "natuer": st.session_state.natuer,
                "current_session": st.session_state.current_session,
                "messages": st.session_state.messages,
                "major": st.session_state.major
            }
        if not os.path.exists("sessions"):
                os.mkdir("sessions")
        with open(f"./sessions/{st.session_state.current_session}.json",'w',encoding="utf-8") as fs:
                json.dump(session_data,fs,ensure_ascii=False,indent=2)

# 生成会话唯一标识符
def get_session_name():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

# 加载会话列表
def load_sessions():
    session_list = []

    if os.path.exists("sessions"):
        file_list = os.listdir("sessions")
        for filename in file_list:
            if filename.endswith('.json'):
                session_list.append(filename[:-5])
    session_list.sort(reverse=True)
    return session_list

# 加载指定信息
def load_session(session_name):
    try:
        if os.path.exists(f"./sessions/{session_name}.json"):
            with open(f"./sessions/{session_name}.json","r",encoding="utf-8") as fs:
                session_data = json.load(fs)
                st.session_state.messages = session_data["messages"]
                st.session_state.nick_name = session_data["nick_name"]
                st.session_state.natuer = session_data["natuer"]
                st.session_state.current_session = session_data["current_session"]
                st.session_state.messmajorages = session_data["major"]
    except Exception as err:
        st.error("加载会话失败！")

# 删除会话
def delete_session(session_name):
    try:
        if os.path.exists(f"./sessions/{session_name}.json"):
            os.remove(f"./sessions/{session_name}.json")

            if session_name == st.session_state.current_session:
                st.session_state.messages = []
                st.session_state.current_session = get_session_name()
    except Exception:
        st.error("删除会话失败！")

# 初始化
if 'messages' not in st.session_state:
    st.session_state.messages = []

if "nick_name" not in st.session_state:
    st.session_state.nick_name = "Melony"

if "major" not in st.session_state:
    st.session_state.major = '高级程序员'

if "natuer" not in st.session_state:
    st.session_state.natuer = '负责、精益求精、细心、专业'

if "current_session" not in st.session_state:
    st.session_state.current_session = get_session_name()

# 侧边栏输入
with st.sidebar:
    st.title("自定义AI大模型")
    st.subheader("AI控制面板")

    if st.button("新建会话",width="stretch",icon="📄",type="primary"):
        save_session()
        # 创建新会话
        if st.session_state.messages:
            st.session_state.messages = []
            st.session_state.current_session = get_session_name()
            save_session()
            st.rerun()
    
    st.text("历史会话")
    sesssion_list = load_sessions()
    for session in sesssion_list:
        col1,col2 = st.columns([4,1])
        with col1:
            if st.button(session,width="stretch",icon="📄",key=f"load_{session}",type="primary" if session == st.session_state.current_session else "secondary"):
                load_session(session)
                st.rerun()
        with col2:
            if st.button("",width="stretch",icon="❌️",key=f"delete_{session}"):
                delete_session(session)
                st.rerun()
    st.divider()

    st.subheader('AI信息')
    nick_name = st.text_input('呢称',placeholder="请输入呢称",value=st.session_state.nick_name)
    if nick_name:
        st.session_state.nick_name = nick_name
    major = st.text_input("专业",placeholder="请输入专业",value=st.session_state.major)
    if major:
        st.session_state.major = major
    natuer = st.text_area("性格",placeholder="请输入性格",value=st.session_state.natuer)
    if natuer:
        st.session_state.natuer = natuer

prompt = st.chat_input("给我发消息吧")
# 提示词
system_prompt = """
                姓名：%s,
                专业：%s,
                性格：%s。
                """
stream = True

st.text(f"会话名称:{st.session_state.current_session}")
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

if prompt:
    st.chat_message("user").write(prompt)
    st.session_state.messages.append({"role":"user","content": prompt})

    res = client.chat.completions.create(
        model="deepseek-chat",
        messages= [
            {"role":"system","content": system_prompt % (st.session_state.nick_name,st.session_state.major,st.session_state.natuer)},
            *st.session_state.messages
        ],
        stream = stream
    )

    #非流式输出
    if not stream:
        st.chat_message("assistant").write(res.choices[0].message.content)
        st.session_state.messages.append({"role":"assistant","content": res.choices[0].message.content})
    #流式输出
    else:
        res_message_empty = st.empty()
        full_res = ""
        for chunk in res:
            if chunk.choices[0].delta.content is not None:
                full_res += chunk.choices[0].delta.content
                res_message_empty.chat_message("assistant").write(full_res)
        st.session_state.messages.append({"role":"assistant","content": full_res})

    save_session()
