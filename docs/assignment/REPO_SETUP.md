> **CP Assignment 1 — CLO1 & CLO3**
> Project Initiation, Charter & Delivery Workspace Setup
> Команда: Nikeka-git (техлид), Kerey404 (данные и курсовая документация)
> Дата сдачи: 2026-12-12
> Трек: Track B — Engineering Governance & Zero-Defect Challenge
> Репозиторий-источник: https://github.com/Nikeka-git/android-fs-ml-research

# Рабочая среда и Track B

## Что уже доступно

В дипломном репозитории-источнике есть `main`, GitHub Issues и шаблон PR с полями для задачи, проверки, материалов и ограничений. На историческом снимке приватной доски от 24 октября было 23 задачи. Он подтверждает прежнюю организацию работы. [Карта задач](https://github.com/Nikeka-git/android-fs-ml-research/blob/2c061920fa6c909d3471823055d7f781fee73a1a/planning/published-issues.json) · [Шаблон PR](https://github.com/Nikeka-git/android-fs-ml-research/blob/2c061920fa6c909d3471823055d7f781fee73a1a/.github/pull_request_template.md) · [Снимок доски](https://github.com/Nikeka-git/android-fs-ml-research/blob/prob-period-1/docs/report/board-and-tasks-2026-10-24.pdf)

| Путь | Назначение |
| --- | --- |
| `.github/` | Шаблон PR и настройки GitHub |
| `modules/` | Модули дипломного проекта |
| `docs/`, `data/`, `evidence/` | Описание исследования, реестры и подтверждения |
| `planning/`, `tools/` | Планирование и проверки источников |
| `docs/assignment/` | Шесть курсовых файлов в отдельном пакете |

## Курсовой backlog

Задачи опубликованы в отдельном публичном курсовом репозитории. 12 декабря GitHub создал исходный коммит `4af992fbc98e37046915bd7aa727bd5c014b70ce` при инициализации `main`. Для подсчёта прямых пушей проверяем изменения после него. [Курсовой репозиторий](https://github.com/Kerey404/capstone-cp-assignment-1) · [Первый коммит](https://github.com/Kerey404/capstone-cp-assignment-1/commit/4af992fbc98e37046915bd7aa727bd5c014b70ce)

У четырёх карточек есть номера GitHub. Исполнители указаны в карточках. Никите отправлено приглашение в курсовой репозиторий. GitHub ожидает его принятия.

| ID | Работа | Исполнитель | Когда готово |
| --- | --- | --- | --- |
| [CP1-01](https://github.com/Kerey404/capstone-cp-assignment-1/issues/1) | Согласовать устав и MVP | Nikeka-git | Оба участника подтвердили S1 и M1–M7, решение записано |
| [CP1-02](https://github.com/Kerey404/capstone-cp-assignment-1/issues/2) | Зафиксировать исходный снимок и контрольные примеры | Kerey404 | Ревизия открывается, для образцов есть ожидаемые поля и метки, приложена проверка реестра по M6–M7 |
| [CP1-03](https://github.com/Kerey404/capstone-cp-assignment-1/issues/3) | Подготовить доску и проверить правила слияния | Nikeka-git | Есть подтверждения защиты ветки, лимита WIP и блокировки PR без одобрения |
| [CP1-04](https://github.com/Kerey404/capstone-cp-assignment-1/issues/4) | Собрать журнал, прослеживаемость и материалы защиты | Kerey404 | Для каждой задачи есть ссылки на критерий, PR, коммит и ревью; показ повторяется по журналу |

## Как провести задачи через GitHub

Используем `Todo → In Progress → Review/QA → Done`. На доске установлен общий лимит WIP: две карточки в `In Progress`. Командное правило: одна активная карточка на человека. [Доска Track B](https://github.com/users/Kerey404/projects/2/views/1) У карточки есть исполнитель, дедлайн, приоритет, тег CLO и проверяемый результат. Назначения сверяем с [RACI](RACI.md).

Рабочая ветка создаётся от `main`. Номер GitHub Issue указывается в PR и сообщениях его коммитов. Автор прикладывает результаты QA. Второй участник проверяет критерии, источники и отсутствие закрытых данных перед одобрением. При дефекте карточка возвращается в работу.

## Доказательства для приёмки Track B

| Проверка | Что предъявить | Статус по этому пакету |
| --- | --- | --- |
| Защита `main` и 0 прямых пушей | Настройка обязательного PR и одного одобрения, история изменений за интервал итерации | GitHub подтвердил правило: PR обязателен, нужно одно одобрение, обход для администраторов отключён. [Настройка main](https://github.com/Kerey404/capstone-cp-assignment-1/settings/branches) · [PR #5 заблокирован до одобрения](https://github.com/Kerey404/capstone-cp-assignment-1/pull/5). |
| Шаблон PR | Ссылка на файл и заполненный курсовой PR | Курсовой шаблон добавлен в ветку PR: [шаблон QA](https://github.com/Kerey404/capstone-cp-assignment-1/blob/82420b62ecf44768654e25aa22f7ff3c8d53640e/.github/pull_request_template.md). [Курсовой PR #5](https://github.com/Kerey404/capstone-cp-assignment-1/pull/5) открыт; независимое ревью ещё требуется. |
| Доска и WIP | Карточки CP1-01–04, лимит и снимок состояния | [Четыре Issue опубликованы](https://github.com/Kerey404/capstone-cp-assignment-1/issues). Четыре карточки видны на [доске](https://github.com/users/Kerey404/projects/2/views/1). Сохранён WIP 2. |
| QA и ревью | Отмеченные проверки и комментарий другого участника | В [журнале QA](QA_LOG.md) зафиксированы результаты M1–M7 в объёме курсового демо. Независимое ревью остаётся открытым. |
| Полная цепочка | Для каждой карточки: критерий S/M → Issue → PR → SHA | Issue #1–4 связаны с [PR #5](https://github.com/Kerey404/capstone-cp-assignment-1/pull/5) и [коммитом пакета](https://github.com/Kerey404/capstone-cp-assignment-1/commit/97ec13f1e4ea95b26d2a625d8262e298f3206283). Результат независимого QA ещё требуется. |
| Внешний аудит | Замечания проверяющей команды и результат исправлений | Требуется провести |

PR #21 пригоден для показа исторического маршрута работы с данными вместе с задачей #7 и коммитом 60c5ca2. Для приёмки курса нужны цепочки именно по курсовым карточкам. [Задача #7](https://github.com/Nikeka-git/android-fs-ml-research/issues/7) · [PR #21](https://github.com/Nikeka-git/android-fs-ml-research/pull/21) · [Коммит 60c5ca2](https://github.com/Nikeka-git/android-fs-ml-research/commit/60c5ca231a5c749a7ef707516d5fa3fcf44b0bca)

Курсовые артефакты загружены в ветку `docs/cp-assignment-1`. Через [PR #5](https://github.com/Kerey404/capstone-cp-assignment-1/pull/5) видны изменения и место для ревью. SHA `97ec13f1e4ea95b26d2a625d8262e298f3206283` указывает на коммит, которым добавили пять файлов к README. [Коммит](https://github.com/Kerey404/capstone-cp-assignment-1/commit/97ec13f1e4ea95b26d2a625d8262e298f3206283)

## Проверка исходных данных для M6–M7

В CSV исходной ревизии проверены формат ID, отсутствие дублей, заполненность описаний и числовая оценка CVSS от 0 до 10. Из 13 строк получено 13 уникальных CVE, пустых описаний и оценок 0, значений вне диапазона 0. Это проверка содержимого CSV. Проверка трёх защитных полей схемы на шести примерах и диагностический прогон на семи входах описаны в [журнале QA](QA_LOG.md). [Исходный коммит](https://github.com/Nikeka-git/android-fs-ml-research/commit/2c061920fa6c909d3471823055d7f781fee73a1a)
