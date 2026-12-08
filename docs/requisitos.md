Documento de Requisitos - Sistema Web de Gestão de Consultório

Versão: 0.1 (Rascunho)

Data: 02/12/2026

1. Visão Geral

Este documento especifica os Requisitos Funcionais (RF), Requisitos Não Funcionais (RNF) e Regras de Negócio (RN) para o desenvolvimento de um sistema web voltado à gestão administrativa e clínica de um consultório, garantindo integridade de dados, controle de acesso e agilidade no atendimento.

2. Requisitos Funcionais (RF)

2.1. Autenticação e Controle de Acesso

RF01 - Login Obrigatório: O sistema deve exigir autenticação via e-mail/usuário e senha para acessar qualquer funcionalidade interna.

RF02 - Recuperação de Senha: O sistema deve permitir que o usuário redefina sua senha através de um link seguro enviado ao seu e-mail cadastrado.

RF03 - Gestão de Perfis de Acesso: O sistema deve diferenciar as permissões entre perfis (ex: Administrador, Médico/Profissional, Recepcionista).

RF04 - Logout: O sistema deve permitir que o usuário encerre sua sessão de forma segura a qualquer momento.

2.2. Cadastros Básicos (CRUDs)

RF05 - CRUD de Usuários do Sistema: Permitir cadastrar, visualizar, editar e inativar/excluir usuários que operam o sistema (recepcionistas, administradores).

RF06 - CRUD de Profissionais de Saúde: Permitir cadastrar, visualizar, editar e inativar profissionais, incluindo dados pessoais, especialidade e número de registro no conselho (ex: CRM, CRO, CRP).

RF07 - CRUD de Pacientes: Permitir cadastrar, visualizar, editar e inativar pacientes, contendo dados pessoais, CPF, contatos (e-mail/telefone), endereço e convênio (se aplicável).

RF08 - CRUD de Especialidades / Procedimentos: Permitir gerenciar as especialidades médicas e os tipos de consultas/procedimentos oferecidos pelo consultório.

2.3. Agendamento e Atendimento

RF09 - CRUD de Agendamentos: Permitir criar, visualizar (em formato de agenda diária/semanal), reagendar e cancelar consultas vinculando um paciente a um profissional em data e hora específicas.

RF10 - Controle de Status da Consulta: Permitir alterar o status do agendamento (ex: Agendado, Confirmado, Em Atendimento, Concluído, Cancelado, Faltou).

RF11 - Prontuário / Histórico de Atendimento: Permitir que o profissional registre evoluções, anamnese e prescrições vinculadas ao paciente e à consulta realizada.

3. Requisitos Não Funcionais (RNF)

3.1. Segurança

RNF01 - Armazenamento Seguro de Senhas (Hash): As senhas dos usuários jamais devem ser armazenadas em texto plano. Devem ser criptografadas utilizando algoritmos de hash seguros e modernos (ex: Argon2id ou bcrypt com salt).

RNF02 - Comunicação Criptografada: Todo o tráfego de dados entre o cliente e o servidor deve ocorrer obrigatoriamente sobre protocolo HTTPS (TLS 1.2 ou superior).

RNF03 - Proteção de Sessão: Os tokens de autenticação (ex: JWT ou cookies de sessão) devem possuir tempo de expiração configurado e flags de segurança (HttpOnly, Secure, SameSite).

RNF04 - Conformidade com a LGPD: O sistema deve garantir a privacidade dos dados sensíveis de saúde dos pacientes, restringindo o acesso ao prontuário apenas a profissionais autorizados.

3.2. Usabilidade e Arquitetura

RNF05 - Responsividade: A interface web deve ser responsiva, adaptando-se adequadamente a telas de desktops, notebooks e tablets.

RNF06 - Feedback Visual de Validação: Os formulários devem exibir mensagens claras e imediatas ao usuário caso algum campo falhe na validação (ex: CPF inválido ou campo obrigatório vazio).

RNF07 - Disponibilidade e Performance: As telas de listagem e agenda devem carregar em menos de 2 segundos em condições normais de rede.

4. Regras de Negócio (RN)

4.1. Segurança e Credenciais

RN01 - Política de Senha Forte: Ao cadastrar ou alterar uma senha, o sistema deve exigir no mínimo:

8 caracteres;

1 letra maiúscula;

1 letra minúscula;

1 número;

1 caractere especial (ex: @, #, $, %, !).

RN02 - Acesso Restrito: Qualquer tentativa de acesso direto a URLs internas sem uma sessão autenticada válida deve redirecionar imediatamente o usuário para a tela de login.

4.2. Validação de Dados

RN03 - Validação Matemática de CPF: O sistema deve validar não apenas a máscara (000.000.000-00), mas também o algoritmo dos dígitos verificadores do CPF. CPFs com todos os dígitos iguais (ex: 111.111.111-11) devem ser rejeitados.

RN04 - Validação de E-mail: O campo de e-mail deve obedecer ao padrão sintático válido (usuario@dominio.extensao).

RN05 - Validação de Telefone: O campo de telefone deve aceitar apenas formatos válidos no padrão brasileiro, exigindo DDD + 8 dígitos (fixo) ou 9 dígitos (celular iniciando com 9).

4.3. Integridade e Bloqueio de Duplicidade

RN06 - Unicidade de CPF: Não é permitido cadastrar dois pacientes ou dois profissionais com o mesmo número de CPF. O sistema deve bloquear o salvamento e alertar que o CPF já consta na base.

RN07 - Unicidade de E-mail de Acesso: O e-mail utilizado para login no sistema deve ser único por usuário.

RN08 - Unicidade de Registro Profissional: Não é permitido cadastrar dois profissionais com o mesmo número de conselho de classe (ex: CRM) dentro do mesmo estado (UF).

RN09 - Conflito de Horários na Agenda: O sistema deve bloquear o agendamento de duas consultas para o mesmo profissional no mesmo dia e horário (ou em intervalos que se sobreponham).

RN10 - Exclusão Lógica (Inativação): Registros que já possuam histórico vinculado (ex: pacientes com consultas realizadas ou profissionais com atendimentos) não podem ser excluídos fisicamente do banco de dados, devendo ser apenas inativados para preservar o histórico clínico e auditoria.