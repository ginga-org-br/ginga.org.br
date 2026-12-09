---
title: Schemas
description: Arquivos oficiais de XML Schema (XSD) e JSON Schema do NCL 4.0, NCL360, NCL 3.1 e NCL 3.0 hospedados em ginga.org.br / ncl.org.br.
---

# Schemas

Este diretório hospeda as definições oficiais de XML Schema (XSD) e schemas auxiliares para TV 3.0 (NCL 4.0 e NCL360) e ISDB-Tb (NCL 3.1 e NCL 3.0), também acessíveis via `https://ncl.org.br/<versão>/...`. Cada pasta de versão organiza os perfis de entrada da linguagem em `profiles/` e as definições modulares em `modules/`.

## Schemas TV 3.0

### NCL4.0

Schemas XML e JSON do NCL 4.0 desenvolvidos pelo Laboratório MidiaCom para a TV 3.0 (ABNT NBR 15606-2:2023), estendendo o perfil modular NCL (`NCL40.xsd`) com efeitos sensoriais (`NCL40Effect.xsd`), suporte multiusuário (`NCL40User.xsd`) e o JSON Schema de perfil de usuário (`user.schema.json`).

#### Perfis (`profiles/`)

- [`https://ncl.org.br/NCL4.0/profiles/CausalConnector.xsd`](https://ncl.org.br/NCL4.0/profiles/CausalConnector.xsd)
- [`https://ncl.org.br/NCL4.0/profiles/NCL40.xsd`](https://ncl.org.br/NCL4.0/profiles/NCL40.xsd)

#### Schemas na Raiz

- [`https://ncl.org.br/NCL4.0/user.schema.json`](https://ncl.org.br/NCL4.0/user.schema.json)

#### Módulos (`modules/`)

- [`https://ncl.org.br/NCL4.0/modules/NCL30Animation.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30Animation.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30CausalConnector.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30CausalConnector.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30CausalConnectorFunctionality.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30CausalConnectorFunctionality.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30CompositeNodeInterface.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30CompositeNodeInterface.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30ConnectorAssessmentExpression.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30ConnectorAssessmentExpression.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30ConnectorBase.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30ConnectorBase.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30ConnectorCausalExpression.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30ConnectorCausalExpression.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30ConnectorCommonPart.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30ConnectorCommonPart.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30ContentControl.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30ContentControl.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30Context.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30Context.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30Descriptor.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30Descriptor.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30DescriptorControl.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30DescriptorControl.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30EntityReuse.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30EntityReuse.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30ExtendedEntityReuse.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30ExtendedEntityReuse.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30Import.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30Import.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30KeyNavigation.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30KeyNavigation.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30Layout.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30Layout.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30Linking.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30Linking.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30Media.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30Media.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30MediaContentAnchor.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30MediaContentAnchor.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30Metainformation.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30Metainformation.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30PropertyAnchor.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30PropertyAnchor.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30Structure.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30Structure.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30SwitchInterface.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30SwitchInterface.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30TestRule.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30TestRule.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30TestRuleUse.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30TestRuleUse.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30Timing.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30Timing.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30Transition.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30Transition.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL30TransitionBase.xsd`](https://ncl.org.br/NCL4.0/modules/NCL30TransitionBase.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL40Effect.xsd`](https://ncl.org.br/NCL4.0/modules/NCL40Effect.xsd)
- [`https://ncl.org.br/NCL4.0/modules/NCL40User.xsd`](https://ncl.org.br/NCL4.0/modules/NCL40User.xsd)

### NCL360

Schemas XML do NCL360 desenvolvidos pelo MultiSenS Lab para aplicações multimídia imersivas em 360 graus e multissensoriais, incluindo o perfil `NCL360.xsd` e seus módulos de layout espacial, mídia e elos.

#### Perfis (`profiles/`)

- [`https://ncl.org.br/NCL360/profiles/NCL360.xsd`](https://ncl.org.br/NCL360/profiles/NCL360.xsd)

#### Módulos (`modules/`)

- [`https://ncl.org.br/NCL360/modules/Layout.xsd`](https://ncl.org.br/NCL360/modules/Layout.xsd)
- [`https://ncl.org.br/NCL360/modules/Link.xsd`](https://ncl.org.br/NCL360/modules/Link.xsd)
- [`https://ncl.org.br/NCL360/modules/Media.xsd`](https://ncl.org.br/NCL360/modules/Media.xsd)

## Schemas ISDB-Tb (TV 2.0 / 2.5)

### NCL3.1

Schemas XML do NCL 3.1 desenvolvidos pelo Laboratório TeleMidia, contendo os perfis `NCL31EDTV.xsd` e `NCL31RawDTV.xsd`, módulos atualizados da linguagem e schemas auxiliares para APIs de mídia/entrada, comandos de edição e metadados de seção.

#### Perfis (`profiles/`)

- [`https://ncl.org.br/NCL3.1/profiles/NCL31EDTV.xsd`](https://ncl.org.br/NCL3.1/profiles/NCL31EDTV.xsd)
- [`https://ncl.org.br/NCL3.1/profiles/NCL31RawDTV.xsd`](https://ncl.org.br/NCL3.1/profiles/NCL31RawDTV.xsd)

#### Auxiliares (`auxiliary/`)

- [`https://ncl.org.br/NCL3.1/auxiliary/MediaAPI.xsd`](https://ncl.org.br/NCL3.1/auxiliary/MediaAPI.xsd)
- [`https://ncl.org.br/NCL3.1/auxiliary/NCL31EdCommand.xsd`](https://ncl.org.br/NCL3.1/auxiliary/NCL31EdCommand.xsd)
- [`https://ncl.org.br/NCL3.1/auxiliary/NCL31SectionMetadataFile.xsd`](https://ncl.org.br/NCL3.1/auxiliary/NCL31SectionMetadataFile.xsd)
- [`https://ncl.org.br/NCL3.1/auxiliary/inputAPI.xsd`](https://ncl.org.br/NCL3.1/auxiliary/inputAPI.xsd)

#### Módulos (`modules/`)

- [`https://ncl.org.br/NCL3.1/modules/NCL31Animation.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31Animation.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31CausalConnector.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31CausalConnector.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31CausalConnectorFunctionality.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31CausalConnectorFunctionality.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31CompositeNodeInterface.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31CompositeNodeInterface.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31ConnectorAssessmentExpression.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31ConnectorAssessmentExpression.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31ConnectorBase.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31ConnectorBase.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31ConnectorCausalExpression.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31ConnectorCausalExpression.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31ConnectorCommonPart.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31ConnectorCommonPart.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31ContentControl.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31ContentControl.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31Context.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31Context.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31Descriptor.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31Descriptor.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31DescriptorControl.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31DescriptorControl.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31EntityReuse.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31EntityReuse.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31ExtendedEntityReuse.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31ExtendedEntityReuse.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31Import.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31Import.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31KeyNavigation.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31KeyNavigation.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31Layout.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31Layout.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31Linking.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31Linking.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31Media.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31Media.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31MediaContentAnchor.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31MediaContentAnchor.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31Metainformation.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31Metainformation.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31PropertyAnchor.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31PropertyAnchor.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31Structure.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31Structure.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31SwitchInterface.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31SwitchInterface.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31TestRule.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31TestRule.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31TestRuleUse.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31TestRuleUse.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31Timing.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31Timing.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31Transition.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31Transition.xsd)
- [`https://ncl.org.br/NCL3.1/modules/NCL31TransitionBase.xsd`](https://ncl.org.br/NCL3.1/modules/NCL31TransitionBase.xsd)

### NCL3.0

Schemas XML originais do NCL 3.0 desenvolvidos pelo Laboratório TeleMidia para o ISDB-Tb (ABNT NBR 15606-2 / ITU-T H.761), incluindo os perfis Enhanced (`NCL30EDTV.xsd`) e Basic (`NCL30BDTV.xsd`), comandos de edição ao vivo (`NCL30EdCommand.xsd`) e os módulos da linguagem.

#### Perfis (`profiles/`)

- [`https://ncl.org.br/NCL3.0/profiles/CausalConnector.xsd`](https://ncl.org.br/NCL3.0/profiles/CausalConnector.xsd)
- [`https://ncl.org.br/NCL3.0/profiles/NCL30BDTV.xsd`](https://ncl.org.br/NCL3.0/profiles/NCL30BDTV.xsd)
- [`https://ncl.org.br/NCL3.0/profiles/NCL30EDTV.xsd`](https://ncl.org.br/NCL3.0/profiles/NCL30EDTV.xsd)
- [`https://ncl.org.br/NCL3.0/profiles/NCL30EdCommand.xsd`](https://ncl.org.br/NCL3.0/profiles/NCL30EdCommand.xsd)

#### Módulos (`modules/`)

- [`https://ncl.org.br/NCL3.0/modules/NCL30Animation.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30Animation.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30CausalConnector.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30CausalConnector.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30CausalConnectorFunctionality.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30CausalConnectorFunctionality.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30CompositeNodeInterface.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30CompositeNodeInterface.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30ConnectorAssessmentExpression.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30ConnectorAssessmentExpression.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30ConnectorBase.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30ConnectorBase.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30ConnectorCausalExpression.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30ConnectorCausalExpression.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30ConnectorCommonPart.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30ConnectorCommonPart.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30ContentControl.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30ContentControl.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30Context.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30Context.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30Descriptor.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30Descriptor.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30DescriptorControl.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30DescriptorControl.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30EntityReuse.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30EntityReuse.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30ExtendedEntityReuse.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30ExtendedEntityReuse.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30Import.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30Import.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30KeyNavigation.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30KeyNavigation.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30Layout.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30Layout.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30Linking.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30Linking.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30Media.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30Media.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30MediaContentAnchor.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30MediaContentAnchor.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30Metainformation.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30Metainformation.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30PropertyAnchor.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30PropertyAnchor.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30Structure.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30Structure.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30SwitchInterface.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30SwitchInterface.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30TestRule.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30TestRule.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30TestRuleUse.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30TestRuleUse.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30Timing.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30Timing.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30Transition.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30Transition.xsd)
- [`https://ncl.org.br/NCL3.0/modules/NCL30TransitionBase.xsd`](https://ncl.org.br/NCL3.0/modules/NCL30TransitionBase.xsd)
