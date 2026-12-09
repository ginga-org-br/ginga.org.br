---
title: Schemas
description: Arquivos oficiais de XML Schema (XSD) e JSON Schema do NCL 4.0, NCL360, NCL 3.1 e NCL 3.0 hospedados em ginga.org.br / ncl.org.br.
---

# Schemas

Este diretório hospeda as definições oficiais de XML Schema (XSD) e schemas auxiliares para TV 3.0 (NCL 4.0 e NCL360) e ISDB-Tb (NCL 3.1 e NCL 3.0), também acessíveis via `http://www.ncl.org.br/<versão>/...`. Cada pasta de versão organiza os perfis de entrada da linguagem em `profiles/` e as definições modulares em `modules/`.

## Schemas TV 3.0

### NCL4.0

Schemas XML e JSON do NCL 4.0 desenvolvidos pelo Laboratório MidiaCom para a TV 3.0 (ABNT NBR 15606-2:2023), estendendo o perfil modular NCL (`NCL40.xsd`) com efeitos sensoriais (`NCL40Effect.xsd`), suporte multiusuário (`NCL40User.xsd`) e o JSON Schema de perfil de usuário (`user.schema.json`).

#### Perfis (`profiles/`)

- [`NCL4.0/profiles/CausalConnector.xsd`](/NCL4.0/profiles/CausalConnector.xsd)
- [`NCL4.0/profiles/NCL40.xsd`](/NCL4.0/profiles/NCL40.xsd)

#### Schemas na Raiz

- [`NCL4.0/user.schema.json`](/NCL4.0/user.schema.json)

#### Módulos (`modules/`)

- [`NCL4.0/modules/NCL30Animation.xsd`](/NCL4.0/modules/NCL30Animation.xsd)
- [`NCL4.0/modules/NCL30CausalConnector.xsd`](/NCL4.0/modules/NCL30CausalConnector.xsd)
- [`NCL4.0/modules/NCL30CausalConnectorFunctionality.xsd`](/NCL4.0/modules/NCL30CausalConnectorFunctionality.xsd)
- [`NCL4.0/modules/NCL30CompositeNodeInterface.xsd`](/NCL4.0/modules/NCL30CompositeNodeInterface.xsd)
- [`NCL4.0/modules/NCL30ConnectorAssessmentExpression.xsd`](/NCL4.0/modules/NCL30ConnectorAssessmentExpression.xsd)
- [`NCL4.0/modules/NCL30ConnectorBase.xsd`](/NCL4.0/modules/NCL30ConnectorBase.xsd)
- [`NCL4.0/modules/NCL30ConnectorCausalExpression.xsd`](/NCL4.0/modules/NCL30ConnectorCausalExpression.xsd)
- [`NCL4.0/modules/NCL30ConnectorCommonPart.xsd`](/NCL4.0/modules/NCL30ConnectorCommonPart.xsd)
- [`NCL4.0/modules/NCL30ContentControl.xsd`](/NCL4.0/modules/NCL30ContentControl.xsd)
- [`NCL4.0/modules/NCL30Context.xsd`](/NCL4.0/modules/NCL30Context.xsd)
- [`NCL4.0/modules/NCL30Descriptor.xsd`](/NCL4.0/modules/NCL30Descriptor.xsd)
- [`NCL4.0/modules/NCL30DescriptorControl.xsd`](/NCL4.0/modules/NCL30DescriptorControl.xsd)
- [`NCL4.0/modules/NCL30EntityReuse.xsd`](/NCL4.0/modules/NCL30EntityReuse.xsd)
- [`NCL4.0/modules/NCL30ExtendedEntityReuse.xsd`](/NCL4.0/modules/NCL30ExtendedEntityReuse.xsd)
- [`NCL4.0/modules/NCL30Import.xsd`](/NCL4.0/modules/NCL30Import.xsd)
- [`NCL4.0/modules/NCL30KeyNavigation.xsd`](/NCL4.0/modules/NCL30KeyNavigation.xsd)
- [`NCL4.0/modules/NCL30Layout.xsd`](/NCL4.0/modules/NCL30Layout.xsd)
- [`NCL4.0/modules/NCL30Linking.xsd`](/NCL4.0/modules/NCL30Linking.xsd)
- [`NCL4.0/modules/NCL30Media.xsd`](/NCL4.0/modules/NCL30Media.xsd)
- [`NCL4.0/modules/NCL30MediaContentAnchor.xsd`](/NCL4.0/modules/NCL30MediaContentAnchor.xsd)
- [`NCL4.0/modules/NCL30Metainformation.xsd`](/NCL4.0/modules/NCL30Metainformation.xsd)
- [`NCL4.0/modules/NCL30PropertyAnchor.xsd`](/NCL4.0/modules/NCL30PropertyAnchor.xsd)
- [`NCL4.0/modules/NCL30Structure.xsd`](/NCL4.0/modules/NCL30Structure.xsd)
- [`NCL4.0/modules/NCL30SwitchInterface.xsd`](/NCL4.0/modules/NCL30SwitchInterface.xsd)
- [`NCL4.0/modules/NCL30TestRule.xsd`](/NCL4.0/modules/NCL30TestRule.xsd)
- [`NCL4.0/modules/NCL30TestRuleUse.xsd`](/NCL4.0/modules/NCL30TestRuleUse.xsd)
- [`NCL4.0/modules/NCL30Timing.xsd`](/NCL4.0/modules/NCL30Timing.xsd)
- [`NCL4.0/modules/NCL30Transition.xsd`](/NCL4.0/modules/NCL30Transition.xsd)
- [`NCL4.0/modules/NCL30TransitionBase.xsd`](/NCL4.0/modules/NCL30TransitionBase.xsd)
- [`NCL4.0/modules/NCL40Effect.xsd`](/NCL4.0/modules/NCL40Effect.xsd)
- [`NCL4.0/modules/NCL40User.xsd`](/NCL4.0/modules/NCL40User.xsd)

### NCL360

Schemas XML do NCL360 desenvolvidos pelo MultiSenS Lab para aplicações multimídia imersivas em 360 graus e multissensoriais, incluindo o perfil `NCL360.xsd` e seus módulos de layout espacial, mídia e elos.

#### Perfis (`profiles/`)

- [`NCL360/profiles/NCL360.xsd`](/NCL360/profiles/NCL360.xsd)

#### Módulos (`modules/`)

- [`NCL360/modules/Layout.xsd`](/NCL360/modules/Layout.xsd)
- [`NCL360/modules/Link.xsd`](/NCL360/modules/Link.xsd)
- [`NCL360/modules/Media.xsd`](/NCL360/modules/Media.xsd)

## Schemas ISDB-Tb (TV 2.0 / 2.5)

### NCL3.1

Schemas XML do NCL 3.1 desenvolvidos pelo Laboratório TeleMidia, contendo os perfis `NCL31EDTV.xsd` e `NCL31RawDTV.xsd`, módulos atualizados da linguagem e schemas auxiliares para APIs de mídia/entrada, comandos de edição e metadados de seção.

#### Perfis (`profiles/`)

- [`NCL3.1/profiles/NCL31EDTV.xsd`](/NCL3.1/profiles/NCL31EDTV.xsd)
- [`NCL3.1/profiles/NCL31RawDTV.xsd`](/NCL3.1/profiles/NCL31RawDTV.xsd)

#### Auxiliares (`auxiliary/`)

- [`NCL3.1/auxiliary/MediaAPI.xsd`](/NCL3.1/auxiliary/MediaAPI.xsd)
- [`NCL3.1/auxiliary/NCL31EdCommand.xsd`](/NCL3.1/auxiliary/NCL31EdCommand.xsd)
- [`NCL3.1/auxiliary/NCL31SectionMetadataFile.xsd`](/NCL3.1/auxiliary/NCL31SectionMetadataFile.xsd)
- [`NCL3.1/auxiliary/inputAPI.xsd`](/NCL3.1/auxiliary/inputAPI.xsd)

#### Módulos (`modules/`)

- [`NCL3.1/modules/NCL31Animation.xsd`](/NCL3.1/modules/NCL31Animation.xsd)
- [`NCL3.1/modules/NCL31CausalConnector.xsd`](/NCL3.1/modules/NCL31CausalConnector.xsd)
- [`NCL3.1/modules/NCL31CausalConnectorFunctionality.xsd`](/NCL3.1/modules/NCL31CausalConnectorFunctionality.xsd)
- [`NCL3.1/modules/NCL31CompositeNodeInterface.xsd`](/NCL3.1/modules/NCL31CompositeNodeInterface.xsd)
- [`NCL3.1/modules/NCL31ConnectorAssessmentExpression.xsd`](/NCL3.1/modules/NCL31ConnectorAssessmentExpression.xsd)
- [`NCL3.1/modules/NCL31ConnectorBase.xsd`](/NCL3.1/modules/NCL31ConnectorBase.xsd)
- [`NCL3.1/modules/NCL31ConnectorCausalExpression.xsd`](/NCL3.1/modules/NCL31ConnectorCausalExpression.xsd)
- [`NCL3.1/modules/NCL31ConnectorCommonPart.xsd`](/NCL3.1/modules/NCL31ConnectorCommonPart.xsd)
- [`NCL3.1/modules/NCL31ContentControl.xsd`](/NCL3.1/modules/NCL31ContentControl.xsd)
- [`NCL3.1/modules/NCL31Context.xsd`](/NCL3.1/modules/NCL31Context.xsd)
- [`NCL3.1/modules/NCL31Descriptor.xsd`](/NCL3.1/modules/NCL31Descriptor.xsd)
- [`NCL3.1/modules/NCL31DescriptorControl.xsd`](/NCL3.1/modules/NCL31DescriptorControl.xsd)
- [`NCL3.1/modules/NCL31EntityReuse.xsd`](/NCL3.1/modules/NCL31EntityReuse.xsd)
- [`NCL3.1/modules/NCL31ExtendedEntityReuse.xsd`](/NCL3.1/modules/NCL31ExtendedEntityReuse.xsd)
- [`NCL3.1/modules/NCL31Import.xsd`](/NCL3.1/modules/NCL31Import.xsd)
- [`NCL3.1/modules/NCL31KeyNavigation.xsd`](/NCL3.1/modules/NCL31KeyNavigation.xsd)
- [`NCL3.1/modules/NCL31Layout.xsd`](/NCL3.1/modules/NCL31Layout.xsd)
- [`NCL3.1/modules/NCL31Linking.xsd`](/NCL3.1/modules/NCL31Linking.xsd)
- [`NCL3.1/modules/NCL31Media.xsd`](/NCL3.1/modules/NCL31Media.xsd)
- [`NCL3.1/modules/NCL31MediaContentAnchor.xsd`](/NCL3.1/modules/NCL31MediaContentAnchor.xsd)
- [`NCL3.1/modules/NCL31Metainformation.xsd`](/NCL3.1/modules/NCL31Metainformation.xsd)
- [`NCL3.1/modules/NCL31PropertyAnchor.xsd`](/NCL3.1/modules/NCL31PropertyAnchor.xsd)
- [`NCL3.1/modules/NCL31Structure.xsd`](/NCL3.1/modules/NCL31Structure.xsd)
- [`NCL3.1/modules/NCL31SwitchInterface.xsd`](/NCL3.1/modules/NCL31SwitchInterface.xsd)
- [`NCL3.1/modules/NCL31TestRule.xsd`](/NCL3.1/modules/NCL31TestRule.xsd)
- [`NCL3.1/modules/NCL31TestRuleUse.xsd`](/NCL3.1/modules/NCL31TestRuleUse.xsd)
- [`NCL3.1/modules/NCL31Timing.xsd`](/NCL3.1/modules/NCL31Timing.xsd)
- [`NCL3.1/modules/NCL31Transition.xsd`](/NCL3.1/modules/NCL31Transition.xsd)
- [`NCL3.1/modules/NCL31TransitionBase.xsd`](/NCL3.1/modules/NCL31TransitionBase.xsd)

### NCL3.0

Schemas XML originais do NCL 3.0 desenvolvidos pelo Laboratório TeleMidia para o ISDB-Tb (ABNT NBR 15606-2 / ITU-T H.761), incluindo os perfis Enhanced (`NCL30EDTV.xsd`) e Basic (`NCL30BDTV.xsd`), comandos de edição ao vivo (`NCL30EdCommand.xsd`) e os módulos da linguagem.

#### Perfis (`profiles/`)

- [`NCL3.0/profiles/CausalConnector.xsd`](/NCL3.0/profiles/CausalConnector.xsd)
- [`NCL3.0/profiles/NCL30BDTV.xsd`](/NCL3.0/profiles/NCL30BDTV.xsd)
- [`NCL3.0/profiles/NCL30EDTV.xsd`](/NCL3.0/profiles/NCL30EDTV.xsd)
- [`NCL3.0/profiles/NCL30EdCommand.xsd`](/NCL3.0/profiles/NCL30EdCommand.xsd)

#### Módulos (`modules/`)

- [`NCL3.0/modules/NCL30Animation.xsd`](/NCL3.0/modules/NCL30Animation.xsd)
- [`NCL3.0/modules/NCL30CausalConnector.xsd`](/NCL3.0/modules/NCL30CausalConnector.xsd)
- [`NCL3.0/modules/NCL30CausalConnectorFunctionality.xsd`](/NCL3.0/modules/NCL30CausalConnectorFunctionality.xsd)
- [`NCL3.0/modules/NCL30CompositeNodeInterface.xsd`](/NCL3.0/modules/NCL30CompositeNodeInterface.xsd)
- [`NCL3.0/modules/NCL30ConnectorAssessmentExpression.xsd`](/NCL3.0/modules/NCL30ConnectorAssessmentExpression.xsd)
- [`NCL3.0/modules/NCL30ConnectorBase.xsd`](/NCL3.0/modules/NCL30ConnectorBase.xsd)
- [`NCL3.0/modules/NCL30ConnectorCausalExpression.xsd`](/NCL3.0/modules/NCL30ConnectorCausalExpression.xsd)
- [`NCL3.0/modules/NCL30ConnectorCommonPart.xsd`](/NCL3.0/modules/NCL30ConnectorCommonPart.xsd)
- [`NCL3.0/modules/NCL30ContentControl.xsd`](/NCL3.0/modules/NCL30ContentControl.xsd)
- [`NCL3.0/modules/NCL30Context.xsd`](/NCL3.0/modules/NCL30Context.xsd)
- [`NCL3.0/modules/NCL30Descriptor.xsd`](/NCL3.0/modules/NCL30Descriptor.xsd)
- [`NCL3.0/modules/NCL30DescriptorControl.xsd`](/NCL3.0/modules/NCL30DescriptorControl.xsd)
- [`NCL3.0/modules/NCL30EntityReuse.xsd`](/NCL3.0/modules/NCL30EntityReuse.xsd)
- [`NCL3.0/modules/NCL30ExtendedEntityReuse.xsd`](/NCL3.0/modules/NCL30ExtendedEntityReuse.xsd)
- [`NCL3.0/modules/NCL30Import.xsd`](/NCL3.0/modules/NCL30Import.xsd)
- [`NCL3.0/modules/NCL30KeyNavigation.xsd`](/NCL3.0/modules/NCL30KeyNavigation.xsd)
- [`NCL3.0/modules/NCL30Layout.xsd`](/NCL3.0/modules/NCL30Layout.xsd)
- [`NCL3.0/modules/NCL30Linking.xsd`](/NCL3.0/modules/NCL30Linking.xsd)
- [`NCL3.0/modules/NCL30Media.xsd`](/NCL3.0/modules/NCL30Media.xsd)
- [`NCL3.0/modules/NCL30MediaContentAnchor.xsd`](/NCL3.0/modules/NCL30MediaContentAnchor.xsd)
- [`NCL3.0/modules/NCL30Metainformation.xsd`](/NCL3.0/modules/NCL30Metainformation.xsd)
- [`NCL3.0/modules/NCL30PropertyAnchor.xsd`](/NCL3.0/modules/NCL30PropertyAnchor.xsd)
- [`NCL3.0/modules/NCL30Structure.xsd`](/NCL3.0/modules/NCL30Structure.xsd)
- [`NCL3.0/modules/NCL30SwitchInterface.xsd`](/NCL3.0/modules/NCL30SwitchInterface.xsd)
- [`NCL3.0/modules/NCL30TestRule.xsd`](/NCL3.0/modules/NCL30TestRule.xsd)
- [`NCL3.0/modules/NCL30TestRuleUse.xsd`](/NCL3.0/modules/NCL30TestRuleUse.xsd)
- [`NCL3.0/modules/NCL30Timing.xsd`](/NCL3.0/modules/NCL30Timing.xsd)
- [`NCL3.0/modules/NCL30Transition.xsd`](/NCL3.0/modules/NCL30Transition.xsd)
- [`NCL3.0/modules/NCL30TransitionBase.xsd`](/NCL3.0/modules/NCL30TransitionBase.xsd)
