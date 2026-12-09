---
title: Schemas
description: Official NCL 4.0, NCL360, NCL 3.1, and NCL 3.0 XML Schema (XSD) and JSON Schema files hosted on ginga.org.br / ncl.org.br.
---

# Schemas

This directory hosts the official XML Schema (XSD) and auxiliary schema definitions for TV 3.0 (NCL 4.0 and NCL360) and ISDB-Tb (NCL 3.1 and NCL 3.0), also accessible via `https://ncl.org.br/<version>/...`. Each version folder organizes entry-point language profiles under `profiles/` and modular definitions under `modules/`.

## TV 3.0 Schemas

### NCL4.0

NCL 4.0 XML and JSON Schemas authored by MidiaCom Laboratory for TV 3.0 (ABNT NBR 15606-2:2023), extending the modular NCL profile (`NCL40.xsd`) with sensory effects (`NCL40Effect.xsd`), multiuser support (`NCL40User.xsd`), and the user profile JSON Schema (`user.schema.json`).

#### Profiles (`profiles/`)

- [`https://ncl.org.br/NCL4.0/profiles/CausalConnector.xsd`](https://ncl.org.br/NCL4.0/profiles/CausalConnector.xsd)
- [`https://ncl.org.br/NCL4.0/profiles/NCL40.xsd`](https://ncl.org.br/NCL4.0/profiles/NCL40.xsd)

#### Root Schemas

- [`https://ncl.org.br/NCL4.0/user.schema.json`](https://ncl.org.br/NCL4.0/user.schema.json)

#### Modules (`modules/`)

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

NCL360 XML Schemas authored by MultiSenS Lab for 360-degree immersive and multisensory multimedia applications, including the `NCL360.xsd` profile and its spatial layout, media, and link modules.

#### Profiles (`profiles/`)

- [`https://ncl.org.br/NCL360/profiles/NCL360.xsd`](https://ncl.org.br/NCL360/profiles/NCL360.xsd)

#### Modules (`modules/`)

- [`https://ncl.org.br/NCL360/modules/Layout.xsd`](https://ncl.org.br/NCL360/modules/Layout.xsd)
- [`https://ncl.org.br/NCL360/modules/Link.xsd`](https://ncl.org.br/NCL360/modules/Link.xsd)
- [`https://ncl.org.br/NCL360/modules/Media.xsd`](https://ncl.org.br/NCL360/modules/Media.xsd)

## ISDB-Tb (TV 2.0 / 2.5) Schemas

### NCL3.1

NCL 3.1 XML Schemas authored by TeleMidia Laboratory, providing the `NCL31EDTV.xsd` and `NCL31RawDTV.xsd` profiles, updated language modules, and auxiliary schemas for media/input APIs, editing commands, and section metadata files.

#### Profiles (`profiles/`)

- [`https://ncl.org.br/NCL3.1/profiles/NCL31EDTV.xsd`](https://ncl.org.br/NCL3.1/profiles/NCL31EDTV.xsd)
- [`https://ncl.org.br/NCL3.1/profiles/NCL31RawDTV.xsd`](https://ncl.org.br/NCL3.1/profiles/NCL31RawDTV.xsd)

#### Auxiliary (`auxiliary/`)

- [`https://ncl.org.br/NCL3.1/auxiliary/MediaAPI.xsd`](https://ncl.org.br/NCL3.1/auxiliary/MediaAPI.xsd)
- [`https://ncl.org.br/NCL3.1/auxiliary/NCL31EdCommand.xsd`](https://ncl.org.br/NCL3.1/auxiliary/NCL31EdCommand.xsd)
- [`https://ncl.org.br/NCL3.1/auxiliary/NCL31SectionMetadataFile.xsd`](https://ncl.org.br/NCL3.1/auxiliary/NCL31SectionMetadataFile.xsd)
- [`https://ncl.org.br/NCL3.1/auxiliary/inputAPI.xsd`](https://ncl.org.br/NCL3.1/auxiliary/inputAPI.xsd)

#### Modules (`modules/`)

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

Original NCL 3.0 XML Schemas authored by TeleMidia Laboratory for ISDB-Tb (ABNT NBR 15606-2 / ITU-T H.761), including the Enhanced (`NCL30EDTV.xsd`) and Basic (`NCL30BDTV.xsd`) DTV profiles, live editing commands (`NCL30EdCommand.xsd`), and modular language definitions.

#### Profiles (`profiles/`)

- [`https://ncl.org.br/NCL3.0/profiles/CausalConnector.xsd`](https://ncl.org.br/NCL3.0/profiles/CausalConnector.xsd)
- [`https://ncl.org.br/NCL3.0/profiles/NCL30BDTV.xsd`](https://ncl.org.br/NCL3.0/profiles/NCL30BDTV.xsd)
- [`https://ncl.org.br/NCL3.0/profiles/NCL30EDTV.xsd`](https://ncl.org.br/NCL3.0/profiles/NCL30EDTV.xsd)
- [`https://ncl.org.br/NCL3.0/profiles/NCL30EdCommand.xsd`](https://ncl.org.br/NCL3.0/profiles/NCL30EdCommand.xsd)

#### Modules (`modules/`)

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
