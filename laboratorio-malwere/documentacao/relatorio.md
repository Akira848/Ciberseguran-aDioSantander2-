Análise dos Experimentos  
1. Ransomware  
Durante o experimento, foi desenvolvido um programa em Python que realiza uma transformação reversível no conteúdo de arquivos fictícios.  
A implementação utiliza a operação XOR com uma chave fixa, permitindo demonstrar como um programa pode modificar arquivos automaticamente.  
Após a execução, foi possível observar que o conteúdo original dos arquivos deixou de ser legível. Em seguida, utilizando o processo inverso, os arquivos foram recuperados.  
Também foi criada uma mensagem fictícia de resgate.  
Resultado: foi possível compreender o princípio de funcionamento de um ransomware e a importância de manter backups atualizados.  
2. Keylogger  
Foi desenvolvido um simulador de registro de entradas utilizando Python.  
O programa recebe informações digitadas voluntariamente pelo usuário e armazena os dados em um arquivo TXT, juntamente com data e horário.  
O experimento demonstrou como informações digitadas podem ser registradas e armazenadas.  
Resultado: foi possível compreender o conceito de captura de entradas e os riscos relacionados à exposição de informações pessoais.  
3. Comportamentos adicionais estudados  
O desafio também apresenta características como furtividade e envio de informações por e-mail.  
Esses comportamentos foram estudados conceitualmente.  
A furtividade pode dificultar a identificação de um programa malicioso, enquanto a transmissão de dados pode permitir que informações capturadas sejam enviadas para terceiros.  
Essas funcionalidades representam riscos importantes para a segurança da informação.  
4. Considerações  
Os experimentos foram realizados em ambiente isolado, sem conexão com a internet, utilizando exclusivamente arquivos fictícios e entradas voluntárias.  
Nenhuma informação real de terceiros foi utilizada.  
   
   
Medidas de Prevenção e Defesa contra Malwares  
1. Antivírus  
O antivírus é uma ferramenta utilizada para identificar, bloquear e remover programas maliciosos.  
Ele pode utilizar assinaturas de ameaças conhecidas e análise comportamental para identificar atividades suspeitas.  
2. Firewall  
O firewall controla o tráfego de rede, permitindo ou bloqueando conexões conforme regras de segurança estabelecidas.  
É importante para reduzir comunicações não autorizadas e controlar o acesso aos recursos de uma organização.  
3. Sandboxing  
Sandboxing consiste na execução de programas em um ambiente isolado, separado do sistema principal.  
Essa técnica permite analisar comportamentos suspeitos sem expor diretamente os arquivos e recursos do computador utilizado no dia a dia.  
4. Backup  
A realização de backups periódicos é uma das principais estratégias contra ransomware.  
É recomendável manter cópias de segurança em locais separados, incluindo cópias offline, e testar regularmente a recuperação dos arquivos.  
5. Conscientização dos usuários  
Os usuários devem ser orientados a:  
• Não abrir anexos desconhecidos.  
• Evitar links suspeitos.  
• Não instalar programas de fontes não confiáveis.  
• Utilizar senhas fortes e autenticação multifator.  
• Comunicar atividades suspeitas à equipe de TI.  
6. Atualizações de segurança  
Manter sistemas operacionais e aplicativos atualizados ajuda a corrigir vulnerabilidades que podem ser exploradas por agentes maliciosos.  
7. Controle de acesso  
A utilização do princípio do menor privilégio limita as permissões dos usuários e reduz os possíveis danos causados por programas maliciosos.  
8. Conclusão  
A proteção contra malwares depende de um conjunto de medidas técnicas e educativas.  
Antivírus, firewall, backups, atualizações e conscientização dos usuários devem atuar em conjunto para reduzir os riscos e permitir uma resposta adequada a incidentes de segurança.  
