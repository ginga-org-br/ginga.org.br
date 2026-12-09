---
title: Schemas
description: Official NCL 4.0, NCL360, NCL 3.1, and NCL 3.0 XML Schema (XSD) and JSON Schema files hosted on ginga.org.br / ncl.org.br.
---

# Schemas

This directory hosts the official XML Schema (XSD) and auxiliary schema definitions for TV 3.0 (NCL 4.0 and NCL360) and ISDB-Tb (NCL 3.1 and NCL 3.0), also accessible via `http://www.ncl.org.br/<version>/...`. Each version folder organizes entry-point language profiles under `profiles/` and modular definitions under `modules/`.

## TV 3.0 Schemas

### NCL4.0

NCL 4.0 XML and JSON Schemas authored by MidiaCom Laboratory for TV 3.0 (ABNT NBR 15606-2:2023), extending the modular NCL profile (`NCL40.xsd`) with sensory effects (`NCL40Effect.xsd`), multiuser support (`NCL40User.xsd`), and the user profile JSON Schema (`user.schema.json`).

#### Profiles (`profiles/`)

- [`NCL4.0/profiles/CausalConnector.xsd`](/NCL4.0/profiles/CausalConnector.xsd)
- [`NCL4.0/profiles/NCL40.xsd`](/NCL4.0/profiles/NCL40.xsd)

#### Root Schemas

- [`NCL4.0/user.schema.json`](/NCL4.0/user.schema.json)

#### Modules (`modules/`)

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

NCL360 XML Schemas authored by MultiSenS Lab for 360-degree immersive and multisensory multimedia applications, including the `NCL360.xsd` profile and its spatial layout, media, and link modules.

#### Profiles (`profiles/`)

- [`NCL360/profiles/NCL360.xsd`](/NCL360/profiles/NCL360.xsd)

#### Modules (`modules/`)

- [`NCL360/modules/Layout.xsd`](/NCL360/modules/Layout.xsd)
- [`NCL360/modules/Link.xsd`](/NCL360/modules/Link.xsd)
- [`NCL360/modules/Media.xsd`](/NCL360/modules/Media.xsd)

## ISDB-Tb (TV 2.0 / 2.5) Schemas

### NCL3.1

NCL 3.1 XML Schemas authored by TeleMidia Laboratory, providing the `NCL31EDTV.xsd` and `NCL31RawDTV.xsd` profiles, updated language modules, and auxiliary schemas for media/input APIs, editing commands, and section metadata files.

#### Profiles (`profiles/`)

- [`NCL3.1/profiles/NCL31EDTV.xsd`](/NCL3.1/profiles/NCL31EDTV.xsd)
- [`NCL3.1/profiles/NCL31RawDTV.xsd`](/NCL3.1/profiles/NCL31RawDTV.xsd)

#### Auxiliary (`auxiliary/`)

- [`NCL3.1/auxiliary/MediaAPI.xsd`](/NCL3.1/auxiliary/MediaAPI.xsd)
- [`NCL3.1/auxiliary/NCL31EdCommand.xsd`](/NCL3.1/auxiliary/NCL31EdCommand.xsd)
- [`NCL3.1/auxiliary/NCL31SectionMetadataFile.xsd`](/NCL3.1/auxiliary/NCL31SectionMetadataFile.xsd)
- [`NCL3.1/auxiliary/inputAPI.xsd`](/NCL3.1/auxiliary/inputAPI.xsd)

#### Modules (`modules/`)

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

Original NCL 3.0 XML Schemas authored by TeleMidia Laboratory for ISDB-Tb (ABNT NBR 15606-2 / ITU-T H.761), including the Enhanced (`NCL30EDTV.xsd`) and Basic (`NCL30BDTV.xsd`) DTV profiles, live editing commands (`NCL30EdCommand.xsd`), and modular language definitions.

#### Profiles (`profiles/`)

- [`NCL3.0/profiles/CausalConnector.xsd`](/NCL3.0/profiles/CausalConnector.xsd)
- [`NCL3.0/profiles/NCL30BDTV.xsd`](/NCL3.0/profiles/NCL30BDTV.xsd)
- [`NCL3.0/profiles/NCL30EDTV.xsd`](/NCL3.0/profiles/NCL30EDTV.xsd)
- [`NCL3.0/profiles/NCL30EdCommand.xsd`](/NCL3.0/profiles/NCL30EdCommand.xsd)

#### Modules (`modules/`)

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
