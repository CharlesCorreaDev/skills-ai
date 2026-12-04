<a id="installing-on-kubernetes"></a>

# Instalando no Kubernetes

<img src="https://superset.apache.org/img/k8s.png" width="150" />
<br />
<br />

Rodar o Superset no Kubernetes é suportado pelo
[Apache Superset Kubernetes Operator](https://apache.github.io/superset-kubernetes-operator/) oficial.

> **Atenção:** o Helm chart do Superset em
> [`helm/superset`](https://github.com/apache/superset/tree/master/helm/superset)
> está descontinuado e não é recomendado para novas implantações no Kubernetes.

Use a documentação do operator como fonte da verdade para instalação e operação no Kubernetes.
Ela cobre a instalação do operator, a definição de implantações do Superset com custom resources do Kubernetes,
a configuração de dependências, atualizações e fluxos operacionais.

<a id="new-deployments"></a>

## Novas implantações

Comece pela
[documentação do Apache Superset Kubernetes Operator](https://apache.github.io/superset-kubernetes-operator/).

<a id="existing-helm-deployments"></a>

## Implantações existentes com Helm

Quem usa o Helm chart deve planejar a migração para o operator. Siga o
[guia de migração do Helm chart](https://apache.github.io/superset-kubernetes-operator/user-guide/migration/)
para o caminho de migração recomendado.

Até concluir a migração, o material de referência do chart legado continua disponível no
[README do Helm chart](https://github.com/apache/superset/tree/master/helm/superset) descontinuado.

<a id="resources"></a>

## Recursos

- [Documentação do Apache Superset Kubernetes Operator](https://apache.github.io/superset-kubernetes-operator/)
- [Repositório do Apache Superset Kubernetes Operator](https://github.com/apache/superset-kubernetes-operator)
- [Guia de migração do Helm chart](https://apache.github.io/superset-kubernetes-operator/user-guide/migration/)
