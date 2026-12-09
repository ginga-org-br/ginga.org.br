---
title: Schemas
description: Archivos oficiales de XML Schema (XSD) y JSON Schema de NCL 4.0, NCL360, NCL 3.1 y NCL 3.0 alojados en ginga.org.br / ncl.org.br.
---

# Schemas

Este directorio aloja las definiciones oficiales de XML Schema (XSD) y schemas auxiliares para TV 3.0 (NCL 4.0 y NCL360) e ISDB-Tb (NCL 3.1 y NCL 3.0), también accesibles mediante `http://www.ncl.org.br/<versión>/...`. Cada carpeta de versión organiza los perfiles de entrada del lenguaje en `profiles/` y las definiciones modulares en `modules/`.

## Schemas TV 3.0

### NCL4.0

Schemas XML y JSON de NCL 4.0 desarrollados por el Laboratorio MidiaCom para TV 3.0 (ABNT NBR 15606-2:2023), que amplían el perfil modular NCL (`NCL40.xsd`) con efectos sensoriales (`NCL40Effect.xsd`), soporte multiusuario (`NCL40User.xsd`) y el JSON Schema de perfil de usuario (`user.schema.json`).

#### Perfiles (`profiles/`)

- [`NCL4.0/profiles/CausalConnector.xsd`](/NCL4.0/profiles/CausalConnector.xsd)
- [`NCL4.0/profiles/NCL40.xsd`](/NCL4.0/profiles/NCL40.xsd)

#### Schemas en la Raíz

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

Schemas XML de NCL360 desarrollados por MultiSenS Lab para aplicaciones multimedia inmersivas de 360 grados y multisensoriales, incluido el perfil `NCL360.xsd` y sus módulos de diseño espacial, medios y enlaces.

#### Perfiles (`profiles/`)

- [`NCL360/profiles/NCL360.xsd`](/NCL360/profiles/NCL360.xsd)

#### Módulos (`modules/`)

- [`NCL360/modules/Layout.xsd`](/NCL360/modules/Layout.xsd)
- [`NCL360/modules/Link.xsd`](/NCL360/modules/Link.xsd)
- [`NCL360/modules/Media.xsd`](/NCL360/modules/Media.xsd)

## Schemas ISDB-Tb (TV 2.0 / 2.5)

### NCL3.1

Schemas XML de NCL 3.1 desarrollados por el Laboratorio TeleMidia, que incluyen los perfiles `NCL31EDTV.xsd` y `NCL31RawDTV.xsd`, módulos actualizados del lenguaje y schemas auxiliares para APIs de medios/entrada, comandos de edición y metadatos de sección.

#### Perfiles (`profiles/`)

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

Schemas XML originales de NCL 3.0 desarrollados por el Laboratorio TeleMidia para ISDB-Tb (ABNT NBR 15606-2 / UIT-T H.761), incluidos los perfiles Enhanced (`NCL30EDTV.xsd`) y Basic (`NCL30BDTV.xsd`), comandos de edición en vivo (`NCL30EdCommand.xsd`) y los módulos del lenguaje.

#### Perfiles (`profiles/`)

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
