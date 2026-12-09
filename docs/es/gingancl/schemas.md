---
title: Schemas
description: Archivos oficiales de XML Schema (XSD) y JSON Schema de NCL 4.0, NCL360, NCL 3.1 y NCL 3.0 alojados en ginga.org.br / ncl.org.br.
---

# Schemas

Este directorio aloja las definiciones oficiales de XML Schema (XSD) y schemas auxiliares para TV 3.0 (NCL 4.0 y NCL360) e ISDB-Tb (NCL 3.1 y NCL 3.0), también accesibles mediante `https://ncl.org.br/<versión>/...`. Cada carpeta de versión organiza los perfiles de entrada del lenguaje en `profiles/` y las definiciones modulares en `modules/`.

## Schemas TV 3.0

### NCL4.0

Schemas XML y JSON de NCL 4.0 desarrollados por el Laboratorio MidiaCom para TV 3.0 (ABNT NBR 15606-2:2023), que amplían el perfil modular NCL (`NCL40.xsd`) con efectos sensoriales (`NCL40Effect.xsd`), soporte multiusuario (`NCL40User.xsd`) y el JSON Schema de perfil de usuario (`user.schema.json`).

#### Perfiles (`profiles/`)

- [`https://ncl.org.br/NCL4.0/profiles/CausalConnector.xsd`](https://ncl.org.br/NCL4.0/profiles/CausalConnector.xsd)
- [`https://ncl.org.br/NCL4.0/profiles/NCL40.xsd`](https://ncl.org.br/NCL4.0/profiles/NCL40.xsd)

#### Schemas en la Raíz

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

Schemas XML de NCL360 desarrollados por MultiSenS Lab para aplicaciones multimedia inmersivas de 360 grados y multisensoriales, incluido el perfil `NCL360.xsd` y sus módulos de diseño espacial, medios y enlaces.

#### Perfiles (`profiles/`)

- [`https://ncl.org.br/NCL360/profiles/NCL360.xsd`](https://ncl.org.br/NCL360/profiles/NCL360.xsd)

#### Módulos (`modules/`)

- [`https://ncl.org.br/NCL360/modules/Layout.xsd`](https://ncl.org.br/NCL360/modules/Layout.xsd)
- [`https://ncl.org.br/NCL360/modules/Link.xsd`](https://ncl.org.br/NCL360/modules/Link.xsd)
- [`https://ncl.org.br/NCL360/modules/Media.xsd`](https://ncl.org.br/NCL360/modules/Media.xsd)

## Schemas ISDB-Tb (TV 2.0 / 2.5)

### NCL3.1

Schemas XML de NCL 3.1 desarrollados por el Laboratorio TeleMidia, que incluyen los perfiles `NCL31EDTV.xsd` y `NCL31RawDTV.xsd`, módulos actualizados del lenguaje y schemas auxiliares para APIs de medios/entrada, comandos de edición y metadatos de sección.

#### Perfiles (`profiles/`)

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

Schemas XML originales de NCL 3.0 desarrollados por el Laboratorio TeleMidia para ISDB-Tb (ABNT NBR 15606-2 / UIT-T H.761), incluidos los perfiles Enhanced (`NCL30EDTV.xsd`) y Basic (`NCL30BDTV.xsd`), comandos de edición en vivo (`NCL30EdCommand.xsd`) y los módulos del lenguaje.

#### Perfiles (`profiles/`)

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
