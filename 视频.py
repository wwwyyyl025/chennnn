import streamlit as st

st.set_page_config(page_title='视频网站',page_icon='🎥')

video_url=[{'url':'https://www.w3school.com.cn/example/html5/mov_bbb.mp4',
            'title':'动漫',
            'episode':'1'},
           {'url':'https://www.w3schools.com/html/movie.mp4',
            'title':'动漫',
            'episode':'2'},
           {'url':'https://media.w3.org/2010/05/sintel/trailer.mp4',
            'title':'动漫',
            'episode':'1'}]

if 'ind' not in st.session_state:
    st.session_state['ind']=0

st.video(video_url[st.session_state['ind']]['url'])

c1,c2,c3=st.columns(3)

def play(arg):
    st.text(arg)

with c1:
    st.button('第1集',use_container_width=True,on_click=play,args=('1'))

with c2:
    st.button('第2集',use_container_width=True,on_click=play,args=('2'))

with c3:
    st.button('第3集',use_container_width=True,on_click=play,args=('3'))

