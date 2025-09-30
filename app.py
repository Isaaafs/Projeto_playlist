import streamlit as st


generos = {
    'Sertanjo' : {
        'Henrique e juliano' : 'https://www.youtube.com/watch?v=IgEGq_QgrqY&list=RDIgEGq_QgrqY&start_radio=1',
        'Jorge e Mateus' : 'https://www.youtube.com/watch?v=YZT1U2rlvyM&list=RDYZT1U2rlvyM&start_radio=1',
        'Zé neto e Cristiano' : 'https://www.youtube.com/watch?v=IFdMqOi5tkU&list=RDIFdMqOi5tkU&start_radio=1',
        'Simone Mendes' : 'https://www.youtube.com/watch?v=KPQkb2AuXSw&list=RDKPQkb2AuXSw&start_radio=1',
},
    'Pagode' : {
        'Exaltasamba' : 'https://www.youtube.com/watch?v=pJyBdoc9w9U&list=RDpJyBdoc9w9U&start_radio=1',
        'Grupo revelação' : 'https://www.youtube.com/watch?v=WKpyK0VkdSA&list=RDWKpyK0VkdSA&start_radio=1',
        'Periclés' : 'https://www.youtube.com/watch?v=6p3ETYgcEN8&list=RD6p3ETYgcEN8&start_radio=1',
        'Pixote' : 'https://www.youtube.com/watch?v=RoH_89bn09M&list=RDRoH_89bn09M&start_radio=1',
},
    'R&B' : {

        'Sza' : 'https://www.youtube.com/watch?v=JLd09jmEAYA&list=RDJLd09jmEAYA&start_radio=1',
        'Chris Brown' : 'https://www.youtube.com/watch?v=oOni4BMeMp0&list=RDoOni4BMeMp0&start_radio=1',
        'Drake' : 'https://www.youtube.com/watch?v=m1a_GqJf02M&list=RDm1a_GqJf02M&start_radio=1',
        'Rihanna' : 'https://www.youtube.com/watch?v=pa14VNsdSYM&list=RDpa14VNsdSYM&start_radio=1',
    },
    'Rap' : {
        'L7nnon' : 'https://www.youtube.com/watch?v=uzSme3PRhZ0&list=PLlk1WxWEtp2NJOL_s_daMHWr61uJkpBK6',
        'Travis Scott' : 'https://www.youtube.com/watch?v=Dst9gZkq1a8&list=RDDst9gZkq1a8&start_radio=1',
        'Eminem' : 'https://www.youtube.com/watch?v=XbGs_qK2PQA&list=RDXbGs_qK2PQA&start_radio=1',
        '50 cent' : 'https://www.youtube.com/watch?v=cDMhlvbOFaM&list=RDcDMhlvbOFaM&start_radio=1',
    }
}




#sidebar---------------------------

st.sidebar.title('BeatWave')
st.sidebar.image('logo.png')


genero = st.sidebar.selectbox('Escolha um genero musical',generos.keys())
artista = st.sidebar.selectbox('Escolha um artista', generos[genero])


#body---------------------------------------------

st.title(artista)
st.markdown('---')
video, sobre = st.tabs(['Video', 'Sobre o artista'])


with video:
    st.video(generos[genero][artista])
    


with sobre:
    if artista == 'Henrique e juliano':
        st.markdown('''
            Dupla formada pelos irmãos Ricardo Henrique Tavares Reis e Edson Alves dos Reis Junior, naturais de Tocantins. Eles começaram a ganhar destaque em 2012 com participações em DVDs de outros artistas e logo estouraram no cenário sertanejo universitário. Conhecidos como “os reis da sofrência”, são referência quando se trata de músicas românticas e emocionantes.
            Principais sucessos: Cuida Bem Dela, Liberdade Provisória, Na Hora da Raiva, Rancorosa.
            Reconhecimento: Um dos shows mais disputados do Brasil, com grande presença em plataformas digitais e recordes de público.
        ''')
    elif artista == 'Jorge e Mateus':
        st.markdown('''
            Dupla de Goiás, formada em 2005. Considerados pioneiros do sertanejo universitário, têm mais de 15 anos de estrada e são apontados como os artistas mais influentes do gênero. O estilo deles mescla baladas românticas e músicas animadas.
            Principais sucessos: Os Anjos Cantam, Propaganda, Se o Amor Tiver Lugar.
            Reconhecimento: Constantes recordistas em streams e sempre presentes entre os artistas mais ouvidos no Brasil.
        ''')
    elif artista == 'Zé neto e Cristiano':
        st.markdown('''
            Naturais de São José do Rio Preto (SP), começaram em 2011 e alcançaram projeção nacional em 2015. São conhecidos pela energia nos shows e músicas de sofrência que viram hits rapidamente.
            Principais sucessos: Notificação Preferida, Largado às Traças, Você Beberia ou Não Beberia?.
            Reconhecimento: Entre os principais nomes do sertanejo atual, dominando rádios e plataformas digitais.
        ''')
    elif artista == 'Simone Mendes':
        st.markdown('''
            Ficou nacionalmente conhecida na dupla Simone & Simaria, que alcançou enorme popularidade com músicas animadas e românticas. Desde 2022, segue carreira solo no sertanejo, com foco em canções que unem romantismo e força feminina.
            Principais sucessos: Erro Gostoso, Dois Tristes.
            Reconhecimento: Uma das vozes femininas mais fortes no gênero sertanejo.
        ''')
    elif artista == 'Exaltasamba':
        st.markdown('''
            Formado em São Bernardo do Campo (SP), foi um dos maiores grupos de pagode e samba romântico do Brasil, principalmente nos anos 90 e 2000. Ficou marcado por letras românticas e melodias contagiantes.
            Principais sucessos: Tá Vendo Aquela Lua, Me Apaixonei Pela Pessoa Errada, Livre Pra Voar.
            Reconhecimento: Influenciaram uma geração inteira do pagode e revelaram nomes como Péricles e Thiaguinho.
        ''')
    elif artista == 'Grupo revelação':
        st.markdown('''
            Originário do Rio de Janeiro, mistura samba de raiz e pagode romântico. Tornou-se famoso por rodas de samba animadas e letras que falam de amor e cotidiano.
            Principais sucessos: Deixa Acontecer, Coração Radiante, Tá Escrito.
            Reconhecimento: Referência do pagode carioca, com grande respeito no samba nacional.
        ''')
    elif artista == 'Periclés':
        st.markdown('''
        Ex-vocalista do Exaltasamba, iniciou carreira solo em 2012. Sua voz grave e inconfundível é uma das mais marcantes do pagode. Suas músicas geralmente falam de amor, saudade e superação.
        Principais sucessos: Até Que Durou, Melhor Eu Ir, Final de Tarde.
        Reconhecimento: Artista consolidado, apelidado de “O Rei da Voz” no pagode.
        ''')
    elif artista == 'Pixote':
        st.markdown('''
            Grupo paulista fundado em 1993, ainda em atividade, com estilo que mescla romantismo e pagode melódico. São muito populares entre os fãs de pagode retrô e atual.
            Principais sucessos: Insegurança, Franqueza, Brilho de Cristal.
            Reconhecimento: Ícone do pagode romântico, com mais de 30 anos de carreira.
        ''')
    elif artista == 'Sza':
        st.markdown('''
            Cantora e compositora norte-americana, grande destaque do R&B contemporâneo. Mistura soul, hip hop e indie em seu estilo.
            Principais sucessos: Kill Bill, Snooze, Good Days.
            Reconhecimento: Vencedora do Grammy, referência feminina no gênero, com letras sobre autoconfiança, amor e vulnerabilidade.
        ''')
    elif artista == 'Chris Brown':
        st.markdown('''
            Cantor, compositor e dançarino norte-americano, ativo desde 2005. Considerado um dos maiores nomes do R&B moderno, mistura pop, rap e hip hop.
            Principais sucessos: With You, Forever, Go Crazy.
            Reconhecimento: Multi-premiado, também reconhecido pelas performances de dança.
        ''')
    elif artista == 'Drake':
        st.markdown('''
            Rapper, cantor e compositor canadense. É um dos artistas mais populares do mundo e mistura rap, R&B e pop em suas músicas.
            Principais sucessos: Hotline Bling, God’s Plan, One Dance.
            Reconhecimento: Um dos músicos mais ouvidos da história do Spotify, recordista de vendas e streams.
        ''')
    elif artista == 'Rihanna':
        st.markdown('''
            Cantora barbadiana que estourou em meados dos anos 2000, transitando entre pop, R&B e dancehall.
            Principais sucessos: Diamonds, Umbrella, Work.
            Reconhecimento: Uma das maiores estrelas da música mundial, empresária de sucesso (Fenty Beauty) e ícone cultural.
        ''')
    elif artista == 'L7nnon':
        st.markdown('''
            Rapper carioca, conhecido pela mistura de rap, trap e funk. Tem letras que falam de vivência, superação e conquistas.
            Principais sucessos: Freio da Blazer, Ai Preto, Perdição.
            Reconhecimento: Um dos rappers mais populares do Brasil, em alta nas plataformas digitais.
        ''')
    elif artista == 'Travis Scott':
        st.markdown('''
            Rapper, cantor e produtor norte-americano. Seu estilo mistura trap, rap e elementos psicodélicos.
            Principais sucessos: Sicko Mode, Goosebumps, Antidote.
            Reconhecimento: Um dos maiores artistas da cena mundial do rap/trap, conhecido também por seus shows grandiosos.
        ''')
    elif artista == 'Eminem':
        st.markdown('''
            Rapper norte-americano, considerado uma lenda do hip hop. Ficou famoso nos anos 90 e 2000 pela lírica agressiva e rimas rápidas.
            Principais sucessos: Lose Yourself, Stan, Without Me.
            Reconhecimento: Um dos maiores rappers de todos os tempos, vencedor de diversos Grammys e até um Oscar de melhor canção.
        ''')
    elif artista == '50 cent':
        st.markdown('''
            Rapper norte-americano que explodiu nos anos 2000. Mistura rap de rua com batidas comerciais.
            Principais sucessos: In da Club, Candy Shop, Many Men.
            Reconhecimento: Ícone do hip hop, empresário e produtor, muito respeitado na cena mundial.
        ''')







#python -m streamlit run app.py