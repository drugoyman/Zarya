# Каталог навыков Зари

Обновлено 14.12.2026. Каталог включает рабочие методики и подготовительные материалы.

| Навык | Назначение |
|---|---|
| [zarya-report-design](skills/zarya-report-design/SKILL.md) | Пульс Зари · дизайн отчётов, графиков и форм, темы Glass, движение и настройки вида |
| [mango-staff-mobile-setup](skills/mango-staff-mobile-setup/SKILL.md) | Мобильные номера Mango, схемы, АОН и порученные тесты |
| [zarya-crm-semantic-layer](skills/zarya-crm-semantic-layer/SKILL.md) | Чтение Озера и интерпретация CRM-показателей |
| [zarya-unrecognized-cities](skills/zarya-unrecognized-cities/SKILL.md) | Только новые незаполненные привязки городов в исходном порядке |
| [zarya-skorozvon-trunks](skills/zarya-skorozvon-trunks/SKILL.md) | Контроль нагрузки и порученная ротация транков Скорозвона |
| [zarya-chatapp-campaigns](skills/zarya-chatapp-campaigns/SKILL.md) | Подготовка и порученные рассылки ChatApp |
| [zarya-campaign-results](skills/zarya-campaign-results/SKILL.md) | История и сравнение результатов рассылок |
| [zarya-call-reconciliation](skills/zarya-call-reconciliation/SKILL.md) | Сопоставление попыток Mango, Скорозвона и МТС |
| [zarya-callcity-testing](skills/zarya-callcity-testing/SKILL.md) | Совместные тесты Talker/CallCity, контроль линии и сохранности исходящего |
| [zarya-crm-incidents](skills/zarya-crm-incidents/SKILL.md) | Хронология повторных лидов и проверка причин |
| [zarya-pulse-development](skills/zarya-pulse-development/SKILL.md) | Разделы Пульса, расчёты и права пользователей |
| [zarya-data-freshness](skills/zarya-data-freshness/SKILL.md) | Диагностика свежести, покрытия и качества аналитики |
| [zarya-bp-audit](skills/zarya-bp-audit/SKILL.md) | Аудит конфигурации БП и доказательств исполнения |
| [zarya-telephony-city-pools](skills/zarya-telephony-city-pools/SKILL.md) | Сверка поставок, каталогов и городских пулов номеров |
| [zarya-admin24-integration](skills/zarya-admin24-integration/SKILL.md) | Разработка связи автора, заявки и уведомлений; backend не включён |
| [zarya-xiaomi-cameras](skills/zarya-xiaomi-cameras/SKILL.md) | Доступность камер Xiaomi, версии, порученное OTA и отчёты по городам |
| [mango-staff-mobile-online](skills/mango-staff-mobile-online/SKILL.md) | Подготовительная онлайн-версия; рабочего облачного подключения и записи нет |

| [zarya-client-questionnaire](skills/zarya-client-questionnaire/SKILL.md) | Логика анкеты КЦ и подготовка переноса в Битрикс24 |

## Последнее дополнение

14.12.2026 в [навыке дизайна](skills/zarya-report-design/SKILL.md) объединены [три оформления и 17 настроек вида](skills/zarya-report-design/references/pulse-ui.md), [базовые стили CSS](skills/zarya-report-design/assets/pulse.css) и проверки интерактивных отчётов.

13.12.2026 добавлен [дизайн отчётов и приложений](skills/zarya-report-design/SKILL.md). В навыке ChatApp опубликована [спецификация импорта лидов из Битрикс24](skills/zarya-chatapp-campaigns/references/bitrix-lead-import.md).

Добавлен zarya-xiaomi-cameras: полный каталог камер, независимые статусы доступности/прошивки, сравнение срезов и порученное OTA через устойчивую очередь. Исторические числа устройств, версии и таймауты не являются текущей конфигурацией. Код сервиса, доступы и данные устройств не публикуются.

Оформлены оставшиеся четыре навыка: свежесть аналитики, аудит бизнес-процессов, городские пулы телефонии и интеграция Админ24. Вместе с ранее добавленными шестью они закрывают все десять направлений исходного плана.

Навык описывает воспроизводимую процедуру и границы доказательств; это не утверждение о текущем состоянии сервера или установленной интеграции. Админ24: проверенный локальный прототип поддерживает черновики, но не создаёт внешние заявки и не отправляет уведомления. Реальная идентификация и установка требуют отдельной проверки. Код прототипа не входит в этот репозиторий.

## Границы

Озеро и аналитические БД — только чтение. Навыки не разрешают запуск БП, рассылок, ETL/backfill, изменение учётки сборщика, телефонии или инфраструктуры по одному запросу анализа.

Неопознанные города: стандартный ответ содержит только текущие незаполненные строки в исходном порядке как «Исходный город → Город привязки», без таблицы и пояснений. Сверка поставок и городских пулов — отдельная задача, не заменяет этот формат.

Подключения, карты полей, рабочие скрипты, backend и клиентские данные задаются локально. Для навыков Зари установите также zarya-crm-semantic-layer. Подготовительный mango-staff-mobile-online требует отдельного сервера инструментов и не выполняет запись в Mango.


## Анкета КЦ (29.10.2026)

[zarya-client-questionnaire](skills/zarya-client-questionnaire/SKILL.md) — статически восстановленные формулы, ограничения и проектирование переноса. Исходный XLSM, подключения и клиентские данные не включены. Проверка структуры не означает тест в Excel или внедрение в CRM.
