FROM jenkins/jenkins:lts
USER root
RUN apt-get update && apt-get install -y --no-install-recommends python3 python3-pip python3-venv chromium chromium-driver curl ca-certificates && rm -rf /var/lib/apt/lists/*
ARG ALLURE_VERSION=2.29.0
RUN curl -fLsS "https://github.com/allure-framework/allure2/releases/download/${ALLURE_VERSION}/allure-${ALLURE_VERSION}.tgz" -o /tmp/allure.tgz && tar -xzf /tmp/allure.tgz -C /opt && ln -s /opt/allure-${ALLURE_VERSION} /opt/allure && rm /tmp/allure.tgz
ENV PATH="/opt/allure/bin:${PATH}"
USER jenkins
RUN jenkins-plugin-cli --plugins workflow-aggregator git pipeline-stage-view allure-jenkins-plugin
