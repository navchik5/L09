# Лабораторная работа: Развёртывание приложения Flask + Redis в Kubernetes (Minikube) и настройка Ingress

## 1. Цель работы
Изучение развёртывания многокомпонентных приложений в локальном кластере Kubernetes (`minikube`) с использованием ресурсов `Deployment`, `Service` и `Ingress`. Настройка маршрутизации внешнего HTTP-трафика по доменному имени `devops-flask-app.com`, проверка счётчика посещений на базе Redis и обновление версии образа приложения.

---

## 2. Настройка локального домена и проброса портов
Для обращения к приложению по домену `devops-flask-app.com` добавлена запись в файл `hosts`, в параметрах сети VirtualBox настроено правило проброса портов (`127.0.0.1:8000` → `10.0.2.4:80`), а в кластере запущен туннель `minikube tunnel --bind-address 10.0.2.4`

<img width="676" height="173" alt="image" src="https://github.com/user-attachments/assets/6bdbb986-6cf7-4fee-a8c1-1af0b2d8bb66" />


---

## 3. Развёртывание стека Flask + Redis и проверка Ingress
Манифесты `Deployment` и `Service` для Redis и Flask (`service-devops`, порт `8000`), а также `Ingress` (`flask-ingress`, `ingressClassName: nginx`) с правилом для хоста `devops-flask-app.com` применены через `kubectl apply`. Проверка маршрутизации через `curl` подтвердила корректный ответ (`HTTP/1.1 200 OK`)

```bash
curl -i -H "Host: devops-flask-app.com" [http://10.0.2.4:80](http://10.0.2.4:80)
```

<img width="837" height="168" alt="image" src="https://github.com/user-attachments/assets/e0d2c6b8-52ac-480b-b4aa-524fc1ce08ea" />


---

## 4. Проверка работы приложения в браузере (версия `v5`)
При переходе по адресу `http://devops-flask-app.com:8000` в браузере приложение корректно обрабатывает запросы и увеличивает счётчик посещений в Redis при каждом обновлении страницы (`Hello World v5! I have been seen 8 times...`)

<img width="645" height="93" alt="image" src="https://github.com/user-attachments/assets/9b746bad-2979-4db6-be02-ab80ce6984de" />


---

## 5. Обновление версии образа приложения (`v5` → `v1`)
С помощью `minikube image ls` проверены доступные локальные образы (`flask:v5` и `flask:v1`), после чего через `kubectl set image` выполнено обновление образа контейнера в `Deployment`

```bash
minikube image ls | grep flask
kubectl get deployment flask-app -o wide
kubectl set image deployment/flask-app flask=flask:v1
kubectl rollout status deployment/flask-app
```

<img width="493" height="60" alt="Vz2vCkp2FCpDhhdseEdxvHl0DEAWzsCytME9bRgJEkHAYKNOarCMfZwUk5cyegPEFeP8WeJzq4I39x06ASV23USaA85Rfw" src="https://github.com/user-attachments/assets/9561dc39-24b3-4d90-a22f-6e6dd4a7b73a" />


---

## 6. Проверка обновлённой версии в браузере (версия `v1`)
После завершения раскатки (`rollout`) при обновлении страницы по адресу `http://devops-flask-app.com:8000` отобразилась версия `v1` с сохранённым счётчиком посещений из Redis (`Hello World! I have been seen 9 times...`)[cite: 10]. По завершении проверки туннель остановлен, а ресурсы кластера удалены командой `kubectl delete -f flask_redis_k8s/`.

<img width="663" height="101" alt="image" src="https://github.com/user-attachments/assets/113f677c-7056-46a2-af5c-3fe4368220ec" />


---

## 7. Вывод
В ходе лабораторной работы развёрнуто приложение Flask + Redis в локальном кластере Kubernetes (`minikube`), настроена маршрутизация трафика по доменному имени `devops-flask-app.com` через `Ingress` и проверено обновление версии образа в `Deployment` без потери состояния счётчика
