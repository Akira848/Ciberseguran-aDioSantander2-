Laboratório Educacional de Malware com Python

Curso: Formação em Segurança da Informação – DIO

Linguagem: Python

Sistema operacional: Kali Linux

Ambiente: Máquina virtual isolada, sem conexão com a internet.

1\. Introdução

Este projeto foi desenvolvido como atividade prática do curso da Digital Innovation One (DIO), com o objetivo de compreender o funcionamento de ameaças digitais por meio de simulações controladas utilizando Python.

Foram abordados dois tipos de malware: Ransomware e Keylogger.

Os experimentos foram realizados em ambiente isolado, utilizando arquivos fictícios e entradas fornecidas voluntariamente.

2\. Objetivos

• 	Compreender o funcionamento de Ransomware.

• 	Simular a transformação e recuperação de arquivos.

• 	Compreender o conceito de Keylogger.

• 	Registrar entradas em arquivos de texto.

• 	Identificar riscos associados a essas ameaças.

• 	Estudar medidas de prevenção e defesa.

3\. Ambiente utilizado

• 	Kali Linux.

• 	Python 3.

• 	Terminal Linux.

• 	Editor de texto Nano.

• 	Máquina virtual sem conexão com a internet.

Não foram utilizadas bibliotecas externas.

4\. Ransomware Simulado

Foi desenvolvido um programa em Python que utiliza a operação XOR para realizar uma transformação reversível no conteúdo de arquivos de teste.

O programa permite executar a transformação e posteriormente recuperar os arquivos utilizando a mesma chave.

Também foi implementada uma mensagem fictícia de resgate.

O experimento demonstrou como programas maliciosos podem modificar arquivos e comprometer a disponibilidade das informações.

5\. Keylogger Simulado

Foi desenvolvido um programa que recebe entradas voluntárias do usuário e registra as informações em um arquivo TXT.

Os registros possuem data e horário, permitindo observar como informações digitadas podem ser armazenadas por um programa.

A simulação não realiza monitoramento global do teclado nem captura oculta de informações.

6\. Funcionalidades adicionais estudadas

Foram estudados conceitualmente os mecanismos de furtividade e transmissão de informações por e-mail, mencionados na proposta do desafio.

Esses mecanismos não foram implementados, priorizando a segurança e o isolamento do laboratório.

7\. Medidas de prevenção

Foram estudadas as seguintes medidas:

• 	Antivírus e análise comportamental.

• 	Firewall.

• 	Sandbox.

• 	Backups periódicos.

• 	Atualizações de segurança.

• 	Controle de acesso.

• 	Conscientização dos usuários.

8\. Resultados obtidos

Os experimentos permitiram compreender os princípios básicos de funcionamento de duas categorias de malware.

No Ransomware, foi possível transformar e recuperar arquivos fictícios.

No Keylogger, foi possível registrar entradas voluntárias em um arquivo de texto.

O ambiente isolado permitiu realizar os testes sem depender de comunicação externa.

9\. Conclusão

O desenvolvimento deste projeto proporcionou uma experiência prática de programação em Python aplicada à Segurança da Informação.

Foi possível compreender como determinados comportamentos maliciosos podem afetar a confidencialidade, integridade e disponibilidade das informações.

Além da implementação dos simuladores, o estudo reforçou a importância de medidas preventivas, monitoramento e utilização de ambientes controlados para análise de ameaças digitais.

O projeto contribuiu para ampliar os conhecimentos sobre programação, segurança cibernética e prevenção de incidentes.





