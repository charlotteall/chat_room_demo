"""
v3
版本更新
1.添加全局共享缓存 @st.cache_resource
2.添加局部自动刷新功能 @st.fragment(run_every='1s')
3.实现跨设备聊天
"""
import streamlit as st

# 网页标题
st.title('网络对话模拟V3版本')


# TODO 初始化对话状态
@st.cache_resource
def get_shared_message() -> list[dict[str, str]]:
    return [{'role': 'system', 'content': '请开始对话...'}]


shared_messages = get_shared_message()

# 添加侧边用户切换卡(用户在页面中点击时会返回选项中的其中一个)
st.sidebar.header('身份切换')
current_role = st.sidebar.radio('当前你是:', ['用户1', '用户2'])


# todo 统一渲染会话(使用局部刷新)
@st.fragment(run_every='1s')
def display_chat():
    # 打印系统提示
    st.write(shared_messages[0]['content'])
    # 打印用户消息
    for message in shared_messages[1:]:
        # 根据当前用户选择头像
        avatar = '🐥' if message['role'] == '用户1' else '🐑'
        with st.chat_message(message['role'], avatar=avatar):
            st.write(message['content'])


display_chat()

# todo 唯一对话框(配合身份切换)
user_input = st.chat_input(f'正以{current_role}身份输入')

# todo 保存用户输入,并更新状态
if user_input:
    shared_messages.append(
        {'role': current_role,'content': str(user_input)}
    )
    # 打印聊天对话
    print(user_input)
