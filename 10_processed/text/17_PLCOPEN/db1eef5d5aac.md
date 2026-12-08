---
doc_id: db1eef5d5aac
source: 00_raw/17_PLCOPEN/_unzipped/document_dc9bf9e028f3/PLCopen OPC UA Information Model for IEC61131-3 v1.02.pdf
pages: 64
---

<!-- page: 1 -->
F  O  U  N  D  A  T  I  O  N
®

OPC UA Companion-Specification
OPC 30000

OPC UA for Programmable Logic Controllers
based on IEC61131-3

Release 1.02
2020-11-25

<!-- page: 2 -->


<!-- page: 3 -->
Standard
Type:
OPC UA Information Model
for IEC 61131-3
Comments:

Title:
OPC Unified Architecture
for IEC 61131-3
Date:
2020-11-25

Version:
Release1.02
Software:
MS-Word
Editors:

Source:
OPC 30000 - UA Companion
Specification
for
IEC61131-3
Model 1.02.docx

Owner:
Joint working group "OPCF
& PLCopen"
Status:
Release

<!-- page: 4 -->


<!-- page: 5 -->
**CONTENTS**

**FIGURES** ...............................................................................................................................iv

**TABLES** ................................................................................................................................. v

**AGREEMENT OF USE** .......................................................................................................... vii

**REVISION HIGHLIGHTS** ...................................................................................................... viii

1 Scope ............................................................................................................................. 9

2 Normative references ...................................................................................................... 9

3 Terms, definitions and conventions ............................................................................... 10

3.1 Overview ......................................................................................................... 10
3.2 OPC UA for IEC 61131-3 terms ....................................................................... 10
3.3 Abbreviations and symbols .............................................................................. 10
3.4 Conventions used in this document ................................................................. 11
3.4.1 Conventions for Node descriptions ................................................. 11
3.4.2 NodeIds and BrowseNames ........................................................... 12
3.4.2.1 NodeIds ...................................................................................... 12
3.4.2.2 BrowseNames ............................................................................ 12
3.4.3 Common Attributes......................................................................... 12
3.4.3.1 General ...................................................................................... 12
3.4.3.2 Objects ....................................................................................... 13
3.4.3.3 Variables .................................................................................... 13
3.4.3.4 VariableTypes ............................................................................ 13
3.4.3.5 Methods ..................................................................................... 14
3.4.4 Reference to IEC 61131-3 Definitions ............................................ 14
4 General information to IEC 61131-3 and OPC UA ......................................................... 15

4.1 Introduction to IEC 61131-3 ............................................................................. 15
4.1.1 Common Elements ......................................................................... 15
4.1.1.1 Data Typing ................................................................................ 15
4.1.1.2 Ctrl Variables ............................................................................. 15
4.1.1.3 Ctrl Configuration, Ctrl Resources and Ctrl Tasks ....................... 15
4.1.1.4 Ctrl Program Organization Units ................................................. 16
4.1.1.5 Ctrl Functions ............................................................................. 16
4.1.1.6 Ctrl Function Blocks ................................................................... 16
4.1.1.7 Sequential Function Chart .......................................................... 16
4.1.1.8 Ctrl Programs ............................................................................. 16
4.1.2 Programming Languages ............................................................... 16
4.2 Introduction to OPC Unified Architecture ......................................................... 17
4.2.1 What is OPC UA? ........................................................................... 17
4.2.2 Basics of OPC UA .......................................................................... 17
4.2.3 Information modelling in OPC UA ................................................... 18
4.2.3.1 Concepts .................................................................................... 18
4.2.3.2 Namespaces .............................................................................. 22
4.2.3.3 Companion Specifications .......................................................... 22
4.2.3.4 Introduction to OPC UA Devices ................................................. 22
4.3 Introductory Example ....................................................................................... 24
5 Use cases ..................................................................................................................... 27

6 IEC 61131-3 Information Model overview ...................................................................... 28

<!-- page: 6 -->
OPC 30000: 61131-3 Model for PLCs ii V 1.02

7 OPC UA ObjectTypes .................................................................................................... 30

7.1 CtrlConfigurationType ObjectType Definition ................................................... 30
7.1.1 Overview ........................................................................................ 30
7.1.2 Resources components .................................................................. 32
7.1.3 MethodSet components .................................................................. 32
7.2 CtrlResourceType ObjectType Definition ......................................................... 32
7.2.1 Overview ........................................................................................ 32
7.2.2 Tasks components ......................................................................... 34
7.2.3 Programs components ................................................................... 34
7.2.4 MethodSet components .................................................................. 34
7.3 CtrlProgramOrganizationUnitType ObjectType Definition ................................. 34
7.4 CtrlProgramType ObjectType Definition ........................................................... 36
7.5 CtrlFunctionBlockType ObjectType Definition .................................................. 37
7.6 CtrlTaskType ObjectType Definition ................................................................ 38
7.7 SFCType ObjectType Definition ....................................................................... 39
8 Reference Types ........................................................................................................... 39

8.1 General ........................................................................................................... 39
8.2 HasInputVar .................................................................................................... 39
8.3 HasOutputVar .................................................................................................. 40
8.4 HasInOutVar ................................................................................................... 40
8.5 HasLocalVar .................................................................................................... 41
8.6 HasExternalVar ............................................................................................... 41
8.7 With ................................................................................................................ 41
9 Definition of Ctrl Variable Attributes and Properties ....................................................... 42

9.1 Common Attributes .......................................................................................... 42
9.2 DataType ........................................................................................................ 43
9.2.1 Mapping of elementary data types .................................................. 43
9.2.2 Mapping of generic data types ....................................................... 44
9.2.3 Mapping of derived data types ....................................................... 44
9.2.3.1 Mapping of enumerated data types ............................................. 44
9.2.3.2 Mapping of subrange data types ................................................. 45
9.2.3.3 Mapping of array data types ....................................................... 46
9.2.3.4 Mapping of structure data types .................................................. 47
9.3 Variable specific Node Attributes ..................................................................... 50
9.3.1 General .......................................................................................... 50
9.3.2 Access Level .................................................................................. 50
9.4 Variable Properties .......................................................................................... 50
9.4.1 IEC Ctrl Variable Keywords ............................................................ 50
9.4.2 Configuration of OPC UA defined Properties .................................. 51
10 Objects used to organise the AddressSpace structure ................................................... 51

10.1 DeviceSet as entry point for engineering applications (Mandatory) .................. 51
10.2 CtrlTypes Folder for server specific Object Types (Mandatory) ........................ 52
10.3 Entry point for Observation and Operation (Examples) .................................... 53
11 System Architecture ...................................................................................................... 55

11.1 General ........................................................................................................... 55
11.2 Embedded OPC UA Server .............................................................................. 55
11.3 PC based OPC UA Server ............................................................................... 55

<!-- page: 7 -->
OPC 30000: 61131-3 Model for PLCs iii V 1.02

11.4 PC based OPC UA Server with engineering capabilities .................................. 55
12 Profiles and Namespaces .............................................................................................. 55

12.1 Namespace Metadata ...................................................................................... 55
12.2 Conformance Units and Profiles ...................................................................... 56
12.3 Server Facets .................................................................................................. 56
12.4 Client Facets ................................................................................................... 57
12.5 Handling of OPC UA Namespaces ................................................................... 57
Annex A (normative): IEC 61131-3 Namespace and mappings ............................................. 59

A.1 Namespace and identifiers for IEC 61131-3 Information Model ........................ 59
A.2 Profile URIs for IEC 61131-3 Information Model .............................................. 59
A.3 Namespace for IEC61131-3 Function Blocks ................................................... 59
Annex B (informative): PLCopen XML Additional Data Schema ............................................ 60

B.1 XML Schema ................................................................................................... 60

<!-- page: 8 -->
OPC 30000: 61131-3 Model for PLCs iv V 1.02

**FIGURES**

Figure 1 – Software Model ................................................................................................... 15

Figure 2 – The Scope of OPC UA within an Enterprise ......................................................... 18

Figure 3 – A Basic Object in an OPC UA Address Space ...................................................... 19

Figure 4 – The Relationship between Type Definitions and Instances ................................... 20

Figure 5 – Examples of References between Objects ........................................................... 21

Figure 6 – The OPC UA Information Model Notation ............................................................. 21

Figure 7 – OPC UA Devices Example ................................................................................... 23

Figure 8 – OPC UA Devices Example ................................................................................... 23

Figure 9 – _Ctrl Function Block_ CTU_INT declaration ............................................................. 24

Figure 10 – _Ctrl Function Block_ MyCounter / MyCounter2 instantiation and usage ................ 25

Figure 11 – Introductory Example – OPC UA representation ................................................ 26

Figure 12 – Use case diagram .............................................................................................. 28

Figure 13 – _OPC UA IEC 61131-3 ObjectTypes_ Overview .................................................... 28

Figure 14 – OPC UA IEC 61131-3 Object Instance Example ................................................. 30

Figure 15 – _CtrlConfigurationType_ Overview ........................................................................ 31

Figure 16 – _CtrlResourceType_ Overview .............................................................................. 33

Figure 17 – _CtrlProgramOrganizationUnitType_ Overview ...................................................... 35

Figure 18 – _CtrlProgramType_ Overview ................................................................................ 36

Figure 19 – _CtrlFunctionBlockType_ Overview ....................................................................... 37

Figure 20 – _CtrlTaskType_ Overview ...................................................................................... 38

Figure 21 – Reference Types Overview ................................................................................ 39

Figure 22 – Deprecated Mapping of structure data types ...................................................... 48

Figure 23 – Mapping of structure data types ......................................................................... 48

Figure 24 – Mapping of structure data types to Variable components ................................... 49

Figure 25 – DeviceSet as entry point for engineering applications ........................................ 52

Figure 26 – CtrlTypes Folder used to structure POU types ................................................... 53

Figure 27 – Browse entry point for Operation with Ctrl Resource .......................................... 54

Figure 28 – Browse entry point for Operation with simplified Folder ...................................... 55

Figure 29 – System Architecture........................................................................................... 55

Figure 30 – Example for the use of namespaces in NodeIds and BrowseNames ................... 58

<!-- page: 9 -->
OPC 30000: 61131-3 Model for PLCs v V 1.02

**TABLES**

Table 1 – Examples of DataTypes ........................................................................................ 11

Table 2 – Type Definition Table ............................................................................................ 12

Table 3 – Common Node Attributes ...................................................................................... 13

Table 4 – Common Object Attributes .................................................................................... 13

Table 5 – Common Variable Attributes ................................................................................. 13

Table 6 – Common VariableType Attributes .......................................................................... 14

Table 7 – Common Method Attributes ................................................................................... 14

Table 8 – _CtrlConfigurationType_ Definition ........................................................................... 31

Table 9 – Components of the _Resources Object_ ................................................................... 32

Table 10 – Components of the _CtrlConfigurationType_ _MethodSet_ ......................................... 32

Table 11 – _CtrlResourceType_ Definition ............................................................................... 33

Table 12 – Components of the _Tasks Object_ ........................................................................ 34

Table 13 – Components of the _Programs Object_ ................................................................... 34

Table 14 – Components of the _CtrlResourceType_ _MethodSet_ ............................................... 34

Table 15 – _CtrlProgramOrganizationUnitType_ Definition ....................................................... 35

Table 16 – _CtrlProgramType_ Definition ................................................................................. 36

Table 17 – _CtrlFunctionBlockType_ Definition ........................................................................ 37

Table 18 – _CtrlTaskType_ Definition ....................................................................................... 38

Table 19 – SFC _Type_ Definition ............................................................................................. 39

Table 20 – HasInputVar ReferenceType ............................................................................... 40

Table 21 – HasOutputVar ReferenceType ............................................................................ 40

Table 22 – HasInOutVar ReferenceType .............................................................................. 40

Table 23 – HasLocalVar ReferenceType .............................................................................. 41

Table 24 – HasExternalVar ReferenceType .......................................................................... 41

Table 25 – With ReferenceType ........................................................................................... 42

Table 26 – Common Node Attributes .................................................................................... 42

Table 27 – Mapping IEC 61131-3 elementary data types to OPC UA built in data types ........ 43

Table 28 – Mapping IEC 61131-3 generic data types to OPC UA data types ......................... 44

Table 29 – Enumeration Data Type Definition ....................................................................... 45

Table 30 – Subrange Property Definition .............................................................................. 46

Table 31 – Array Data Type Property Definition .................................................................... 46

Table 32 – Value of the DataTypeDefinition .......................................................................... 49

Table 33 – Variable Node Attributes ..................................................................................... 50

Table 34 – IEC 61131-3 Variable Key Word Property Definition ............................................ 50

Table 35 – Range XML attributes ......................................................................................... 51

Table 36 – CtrlTypes definition ............................................................................................. 52

Table 37 – NamespaceMetadata Object for this Specification ............................................... 56

Table 38 – _Controller Operation Server Facet_ Definition ....................................................... 56

Table 39 – _Controller Engineering Server Facet_ Definition .................................................... 56

Table 40 – _Controller Engineering Client Facet_ Definition ..................................................... 57

Table 41 – Namespaces used in a Controller Server ............................................................ 57

<!-- page: 10 -->
OPC 30000: 61131-3 Model for PLCs vi V 1.02

Table 42 – Namespaces used in this specification ................................................................ 58

Table 43 – Profile URIs ........................................................................................................ 59

<!-- page: 11 -->
OPC 30000: 61131-3 Model for PLCs vii V 1.02

**OPC FOUNDATION, PLCOPEN**

**AGREEMENT OF USE**

COPYRIGHT RESTRICTIONS

This document is provided "as is" by the OPC Foundation and the PLCopen.
Right of use for this specification is restricted to this specification and does not grant rights of use for referred documents.
Right of use for this specification will be granted without cost.
This document may be distributed through computer systems, printed or copied as long as the content remains unchanged
and the document is not modified.
OPC Foundation and PLCopen do not guarantee usability for any purpose and shall not be made liable for any case using
the content of this document.
The user of the document agrees to indemnify OPC Foundation and PLCopen and their officers, directors and agents
harmless from all demands, claims, actions, losses, damages (including damages from personal injuries), costs and
expenses (including attorneys' fees) which are in any way related to activities associated with its use of content from this
specification.
The document shall not be used in conjunction with company advertising, shall not be sold or licensed to any party.
The intellectual property and copyright is solely owned by the OPC Foundation and the PLCopen.

PATENTS

The attention of adopters is directed to the possibility that compliance with or adoption of OPC or PLCopen specifications
may require use of an invention covered by patent rights. OPC Foundation or PLCopen shall not be responsible for identifying
patents for which a license may be required by any OPC or PLCopen specification, or for conducting legal inquiries into the
legal validity or scope of those patents that are brought to its attention. OPC or PLCopen specifications are prospective and
advisory only. Prospective users are responsible for protecting themselves against liability for infringement of patents.

WARRANTY AND LIABILITY DISCLAIMERS

WHILE THIS PUBLICATION IS BELIEVED TO BE ACCURATE, IT IS PROVIDED "AS IS" AND MAY CONTAIN ERRORS OR
MISPRINTS. THE OPC FOUDATION NOR PLCOPEN MAKES NO WARRANTY OF ANY KIND, EXPRESSED OR IMPLIED,
WITH REGARD TO THIS PUBLICATION, INCLUDING BUT NOT LIMITED TO ANY WARRANTY OF TITLE OR OWNERSHIP,
IMPLIED WARRANTY OF MERCHANTABILITY OR WARRANTY OF FITNESS FOR A PARTICULAR PURPOSE OR USE.
IN NO EVENT SHALL THE OPC FOUNDATION NOR PLCOPEN BE LIABLE FOR ERRORS CONTAINED HEREIN OR FOR
DIRECT, INDIRECT, INCIDENTAL, SPECIAL, CONSEQUENTIAL, RELIANCE OR COVER DAMAGES, INCLUDING LOSS
OF PROFITS, REVENUE, DATA OR USE, INCURRED BY ANY USER OR ANY THIRD PARTY IN CONNECTION WITH THE
FURNISHING, PERFORMANCE, OR USE OF THIS MATERIAL, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH
DAMAGES.

The entire risk as to the quality and performance of software developed using this specification is borne by you.

RESTRICTED RIGHTS LEGEND

This Specification is provided with Restricted Rights. Use, duplication or disclosure by the U.S. government is subject to
restrictions as set forth in (a) this Agreement pursuant to DFARs 227.7202-3(a); (b) subparagraph (c)(1)(i) of the Rights in
Technical Data and Computer Software clause at DFARs 252.227-7013; or (c) the Commercial Computer Software Restricted
Rights clause at FAR 52.227-19 subdivision (c)(1) and (2), as applicable. Contractor / manufacturer are the OPC Foundation,
16101 N. 82nd Street, Suite 3B, Scottsdale, AZ, 85260-1830

COMPLIANCE

The combination of PLCopen and OPC Foundation shall at all times be the sole entities that may authorize developers,
suppliers and sellers of hardware and software to use certification marks, trademarks or other special designations to
indicate compliance with these materials as specified within this document. Products developed using this specification may
claim compliance or conformance with this specification if and only if the software satisfactorily meets the certification
requirements set by PLCopen or the OPC Foundation. Products that do not meet these requirements may claim only that
the product was based on this specification and must not claim compliance or conformance with this specification.

TRADEMARKS

Most computer and software brand names have trademarks or registered trademarks. The individual trademarks have not
been listed here.

GENERAL PROVISIONS

Should any provision of this Agreement be held to be void, invalid, unenforceable or illegal by a court, the validity and
enforceability of the other provisions shall not be affected thereby.

This Agreement shall be governed by and construed under the laws of Germany.

This Agreement embodies the entire understanding between the parties with respect to and supersedes any prior

understanding or agreement (oral or written) relating to, this specification.

<!-- page: 12 -->
OPC 30000: 61131-3 Model for PLCs viii V 1.02

**REVISION HIGHLIGHTS**

This section specifies the interesting changes to the previous revisions:

|Version|Date|Description|
|---|---|---|
|1.00.00|March 24, 2010|Release first specification 1.0|
|1.02.00|June 19, 2019|Update to use new UA Companion Specification Template v1.01.11 including<br>additional sections<br>Table 27: Adding additional data types from 3rd edition of IEC61131-3<br>Table 27: Adding Datatype NodeIDs<br>Table 30: Added SubrangeMin, SubrangeMax<br>Table 31: Added Dimensions, IndexMin, IndexMax<br>Table 34: Added RETAIN, NON_RETAIN, CONSTANT, AT<br>Deprecated Mapping of structure data types<br>Updated NodeSet to meet validation tool|

<!-- page: 13 -->
OPC 30000: 61131-3 Model for PLCs 9 V 1.02

**1** **Scope**

This specification was created by a joint working group of the OPC Foundation and PLCopen. It defines
an OPC UA _Information Model_ to represent the IEC 61131-3 architectural models.

It is important that the controller as a main component of automation systems is accessible in the
vertical information integration which will be strongly influenced by OPC UA. OPC UA servers which
represent their underlying manufacturer specific controllers in a similar, IEC 61131-3 based manner
provide a substantial advantage for client applications as e.g. visualizations or MES. Controller
vendors may reduce costs for the development of these OPC UA servers if an OPC UA Information
Model for IEC 61131-3 is used.

OPC Foundation

OPC is the interoperability standard for the secure and reliable exchange of data and information in
the industrial automation space and in other industries. It is platform independent and ensures the
seamless flow of information among devices from multiple vendors. The OPC Foundation is
responsible for the development and maintenance of this standard.

OPC UA is a platform independent service-oriented architecture that integrates all the functionality of
the individual OPC Classic specifications into one extensible framework. This multi-layered approach
accomplishes the original design specification goals of:

Platform independence: from an embedded microcontroller to cloud-based infrastructure

Secure: encryption, authentication, authorization and auditing

Extensible: ability to add new features including transports without affecting existing applications

Comprehensive information modelling capabilities: for defining any model from simple to complex

PLCopen

PLCopen, as an organization active in industrial control, is creating a higher efficiency in your
application software development: in one-off projects as well as in higher volume products. As such it
is based on standard available tools to which extensions are and will be defined.

With results like Motion Control Library, Safety, XML specification, Reusability Level and Conformity
Level, PLCopen made solid contributions to the community, extending the hardware independence
from the software code, as well as reusability of the code and coupling to external software tools. One
of the core activities of PLCopen is focused around IEC 61131-3, the only global standard for industrial
control programming. It harmonizes the way people design and operate industrial controls by
standardizing the programming interface. This allows people with different backgrounds and skills to
create different elements of a program during different stages of the software lifecycle: specification,
design, implementation, testing, installation and maintenance. Yet all pieces adhere to a common
structure and work together harmoniously.

**2** **Normative references**

The following referenced documents are indispensable for the application of this specification. For
dated references, only the edition cited applies. For undated references, the latest edition of the
referenced document (including any amendments) applies.

IEC 61131-3: 2nd Edition, Subset of 3rd Edition, Programmable Controllers – Part 3: Programming
Languages

OPC 10000-1, _OPC Unified Architecture - Part 1: Overview and Concepts_

http://www.opcfoundation.org/UA/Part1/

OPC 10000-2, _OPC Unified Architecture - Part 2: Security Model_

http://www.opcfoundation.org/UA/Part2/

<!-- page: 14 -->
OPC 30000: 61131-3 Model for PLCs 10 V 1.02

OPC 10000-3, _OPC Unified Architecture - Part 3: Address Space Model_

http://www.opcfoundation.org/UA/Part3/

OPC 10000-4, _OPC Unified Architecture - Part 4: Services_

http://www.opcfoundation.org/UA/Part4/

OPC 10000-5, _OPC Unified Architecture - Part 5: Information Model_

http://www.opcfoundation.org/UA/Part5/

OPC 10000-6, _OPC Unified Architecture - Part 6: Mappings_

http://www.opcfoundation.org/UA/Part6/

OPC 10000-7, _OPC Unified Architecture - Part 7: Profiles_

http://www.opcfoundation.org/UA/Part7/

OPC 10000-8, _OPC Unified Architecture - Part 8: Data Access_

http://www.opcfoundation.org/UA/Part8/

OPC 10000-100, _OPC Unified Architecture – Part 100: Devices_

[http://www.opcfoundation.org/UA/Part100/](http://www.opcfoundation.org/UA/Part100/)

**3** **Terms, definitions and conventions**

**3.1** **Overview**

It is assumed that basic concepts of OPC UA information modelling and IEC 61131-3 are understood
in this specification. This specification will use these concepts to describe the IEC 61131-3 Information
Model. For the purposes of this document, the terms and definitions given in OPC 10000-1, OPC
10000-3, OPC 10000-4, OPC 10000-5, OPC 10000-7, OPC 10000-8, OPC 10000-100, IEC 61131-3
as well as the following apply.

To avoid naming conflicts between IEC 61131-3 and OPC UA terms the prefix Ctrl for controller is
used together with IEC 61131-3 terms like _Ctrl Variable_ or _Ctrl Program_ .

Note that OPC UA terms and terms defined in this specification are _italicized_ in the specification.

**3.2** **OPC UA for IEC 61131-3 terms**

**3.2.1**
**Controller**

a digitally operating electronic system, designed for use in an industrial environment, which uses
a programmable memory for the internal storage of user-oriented instructions for implementing
specific functions such as logic, sequencing, timing, counting and arithmetic, to control, through
digital or analogue inputs and outputs, various types of machines or processes

**3.3** **Abbreviations and symbols**

Ctrl Controller
DA Data Access
HDA Historical Data Access
HMI Human-Machine Interface
IEC International Electrotechnical Commission
MES Manufacturing Execution System
PLC Programmable Logic Controller
SCADA Supervisory Control And Data Acquisition
UA Unified Architecture
XML Extensible Markup Language

<!-- page: 15 -->
OPC 30000: 61131-3 Model for PLCs 11 V 1.02

**3.4** **Conventions used in this document**

**3.4.1** **Conventions for Node descriptions**

_Node_ definitions are specified using tables (see Table 2).

_Attributes_ are defined by providing the _Attribute_ name and a value, or a description of the value.

_References_ are defined by providing the _ReferenceType_ name, the _BrowseName_ of the _TargetNode_
and its _NodeClass_ .

  - If the _TargetNode_ is a component of the _Node_ being defined in the table, the _Attributes_ of the
composed _Node_ are defined in the same row of the table.

  - The _DataType_ is only specified for _Variables_ ; “[<number>]” indicates a single-dimensional array,
for multi-dimensional arrays the expression is repeated for each dimension (e.g. [2][3] for a
two-dimensional array). For all arrays the _ArrayDimensions_ is set as identified by <number>
values. If no <number> is set, the corresponding dimension is set to 0, indicating an unknown
size. If no number is provided at all the _ArrayDimensions_ can be omitted. If no brackets are
provided, it identifies a scalar _DataType_ and the _ValueRank_ is set to the corresponding value
(see OPC 10000-3). In addition, _ArrayDimensions_ is set to null or is omitted. If it can be Any or
ScalarOrOneDimension, the value is put into “{<value>}”, so either “{Any}” or
“{ScalarOrOneDimension}” and the _ValueRank_ is set to the corresponding value (see OPC
10000-3) and the _ArrayDimensions_ is set to null or is omitted. Examples are given in Table 1.

**Table 1 – Examples of DataTypes**

|Notation|Data-<br>Type|Value-<br>Rank|Array-<br>Dimensions|Description|
|---|---|---|---|---|
|Int32||-1|omitted or null|A scalar Int32.|
|Int32[]|Int32|1|omitted or {0}|Single-dimensional array of Int32 with an<br>unknown size.|
|Int32[][]|Int32|2|omitted or {0,0}|Two-dimensional array of Int32 with unknown<br>sizes for both dimensions.|
|Int32[3][]|Int32|2|{3,0}|Two-dimensional array of Int32 with a size of 3 for<br>the first dimension and an unknown size for the<br>second dimension.|
|Int32[5][3]|Int32|2|{5,3}|Two-dimensional array of Int32 with a size of 5 for<br>the first dimension and a size of 3 for the second<br>dimension.|
|Int32{Any}|Int32|-2|omitted or null|An Int32 where it is unknown if it is scalar or array<br>with any number of dimensions.|
|Int32{ScalarOrOneDimension}|Int32|-3|omitted or null|An Int32 where it is either a single-dimensional<br>array or a scalar.|

  - The TypeDefinition is specified for _Objects_ and _Variables_ .

  - The TypeDefinition column specifies a symbolic name for a _NodeId_, i.e. the specified _Node_
points with a _HasTypeDefinition_ _Reference_ to the corresponding _Node_ .

  - The _ModellingRule_ of the referenced component is provided by specifying the symbolic name
of the rule in the _ModellingRule_ column. In the _AddressSpace_, the _Node_ shall use a
_HasModellingRule_ _Reference_ to point to the corresponding _ModellingRule_ _Object_ .

If the _NodeId_ of a _DataType_ is provided, the symbolic name of the _Node_ representing the _DataType_
shall be used.

_Nodes_ of all other _NodeClasses_ cannot be defined in the same table; therefore, only the used
_ReferenceType_, their _NodeClass_ and their _BrowseName_ are specified. A reference to another part of
this document points to their definition.

Table 2 illustrates the table. If no components are provided, the DataType, TypeDefinition and
ModellingRule columns may be omitted and only a Comment column is introduced to point to the _Node_
definition.

<!-- page: 16 -->
OPC 30000: 61131-3 Model for PLCs 12 V 1.02

||Table 2 – Type Definition Table|||||
|---|---|---|---|---|---|
|**Attribute**|**Value**|||||
|Attribute name|Attribute value. If it is an optional Attribute that is not set “--“ will be used.|||||
|**References**|**NodeClass**|**BrowseName**|**DataType**|**TypeDefinition**|**ModellingRule**|
|_ReferenceType_ <br>name|_NodeClass_ <br>of the<br>Target_Node_.|_BrowseName_ of the<br>target_Node_. If the<br>_Reference_ is to be<br>instantiated by the<br>server, then the<br>value of the target<br>Node’s<br>BrowseName is “--“.|_DataType_<br>of the<br>referenced<br>_Node_, only<br>applicable<br>for<br>_Variables_.|_TypeDefinition_ of the referenced<br>_Node_, only applicable for<br>_Variables_ and_Objects_.|Referenced<br>_ModellingRule_ of<br>the referenced<br>_Object_.|
|NOTE Notes referencing footnotes of the table content.||||||

Components of _Nodes_ can be complex that is containing components by themselves. The
_TypeDefinition_, _NodeClass_, _DataType_ and _ModellingRule_ can be derived from the type definitions, and
the symbolic name can be created as defined in 3.4.3.1. Therefore, those containing components are
not explicitly specified; they are implicitly specified by the type definitions.

**3.4.2** **NodeIds and BrowseNames**

**3.4.2.1** **NodeIds**

The _NodeIds_ of all _Nodes_ described in this standard are only symbolic names. Annex A defines the
actual _NodeIds_ .

The symbolic name of each _Node_ defined in this specification is its _BrowseName_, or, when it is part
of another _Node_, the _BrowseName_ of the other _Node_, a “.”, and the _BrowseName_ of itself. In this case
“part of” means that the whole has a _HasProperty_ or _HasComponent_ _Reference_ to its part. Since all
_Nodes_ not being part of another _Node_ have a unique name in this specification, the symbolic name is
unique.

The NamespaceUri for all _NodeIds_ defined in this specification is defined in Annex A. The
NamespaceIndex for this NamespaceUri is vendor-specific and depends on the position of the
NamespaceUri in the server namespace table.

Note that this specification not only defines concrete _Nodes_, but also requires that some _Nodes_ shall
be generated, for example one for each _Session_ running on the _Server_ . The _NodeIds_ of those _Nodes_
are _Server_ -specific, including the namespace. But the NamespaceIndex of those _Nodes_ cannot be the
NamespaceIndex used for the _Nodes_ defined in this specification, because they are not defined by
this specification but generated by the _Server_ .

**3.4.2.2** **BrowseNames**

The text part of the _BrowseNames_ for all _Nodes_ defined in this specification is specified in the tables
defining the _Nodes_ . The NamespaceUri for all BrowseNames defined in this specification is defined in
Annex A.

If the _BrowseName_ is not defined by this specification, a namespace index prefix like
‘0:EngineeringUnits’ or ‘2:DeviceRevision’ is added to the _BrowseName_ . This is typically necessary if
a Property of another specification is overwritten or used in the OPC UA types defined in this
specification. Table 42 provides a list of namespaces and their indexes as used in this specification.

**3.4.3** **Common Attributes**

**3.4.3.1** **General**

The _Attributes_ of _Nodes_, their _DataTypes_ and descriptions are defined in OPC 10000-3. Attributes not
marked as optional are mandatory and shall be provided by a _Server_ . The following tables define if
the _Attribute_ value is defined by this specification or if it is server-specific.

For all _Nodes_ specified in this specification, the _Attributes_ named in Table 3 shall be set as specified
in the table.

<!-- page: 17 -->
OPC 30000: 61131-3 Model for PLCs 13 V 1.02

||Table 3 – Common Node Attributes|
|---|---|
|**Attribute**|**Value**|
|DisplayName|The_DisplayName_ is a_LocalizedText_. Each server shall provide the_DisplayName_ identical to<br>the_BrowseName_ of the_Node_ for the LocaleId “en”. Whether the server provides translated<br>names for other LocaleIds is server-specific.|
|Description|Optionally a server-specific description is provided.|
|NodeClass|Shall reflect the_NodeClass_ of the_Node._|
|NodeId|The_NodeId_ is described by_BrowseNames_ as defined in 3.4.2.1.|
|WriteMask|Optionally the_WriteMask_ _Attribute_ can be provided. If the_WriteMask_ _Attribute_ is provided, it<br>shall set all non-server-specific_Attributes_ to not writable. For example, the_Description_ _Attribute_ <br>may be set to writable since a_Server_ may provide a server-specific description for the_Node_. <br>The_NodeId_ shall not be writable, because it is defined for each_Node_ in this specification.|
|UserWriteMask|Optionally the_UserWriteMask_ _Attribute_ can be provided. The same rules as for the_WriteMask_ <br>_Attribute_ apply.|
|RolePermissions|Optionally server-specific role permissions can be provided.|
|UserRolePermissions|Optionally the role permissions of the current Session can be provided. The value is server-<br>specific and depend on the_RolePermissions_ _Attribute_ (if provided) and the current_Session_.|
|AccessRestrictions|Optionally server-specific access restrictions can be provided.|

**3.4.3.2** **Objects**

For all _Objects_ specified in this specification, the _Attributes_ named in Table 4 shall be set as specified
in the Table 4. The definitions for the _Attributes_ can be found in OPC 10000-3.

||Table 4 – Common Object Attributes|
|---|---|
|**Attribute**|**Value**|
|EventNotifier|Whether the_Node_ can be used to subscribe to_Events_ or not is server-specific.|

**3.4.3.3** **Variables**

For all _Variables_ specified in this specification, the _Attributes_ named in Table 5 shall be set as specified
in the table. The definitions for the _Attributes_ can be found in OPC 10000-3.

||Table 5 – Common Variable Attributes|
|---|---|
|**Attribute**|**Value**|
|MinimumSamplingInterval|Optionally, a server-specific minimum sampling interval is provided.|
|AccessLevel|The access level for_Variables_ used for type definitions is server-specific, for all other<br>_Variables_ defined in this specification, the access level shall allow reading; other settings are<br>server-specific.|
|UserAccessLevel|The value for the_UserAccessLevel_ _Attribute_ is server-specific. It is assumed that all<br>_Variables_ can be accessed by at least one user.|
|Value|For_Variables_ used as_InstanceDeclarations,_ the value is server-specific; otherwise it shall<br>represent the value described in the text.|
|ArrayDimensions|If the_ValueRank_ does not identify an array of a specific dimension (i.e._ValueRank_ <= 0) the<br>_ArrayDimensions_ can either be set to null or the_Attribute_ is missing. This behaviour is<br>server-specific.<br>If the_ValueRank_ specifies an array of a specific dimension (i.e._ValueRank_ > 0) then the<br>_ArrayDimensions_ _Attribute_ shall be specified in the table defining the_Variable_.|
|Historizing|The value for the_Historizing_ _Attribute_ is server-specific.|
|AccessLevelEx|If the_AccessLevelEx_ _Attribute_ is provided, it shall have the bits 8, 9, and 10 set to 0,<br>meaning that read and write operations on an individual_Variable_ are atomic, and arrays can<br>be partly written.|

**3.4.3.4** **VariableTypes**

For all _VariableTypes_ specified in this specification, the _Attributes_ named in Table 6 shall be set as
specified in the table. The definitions for the _Attributes_ can be found in OPC 10000-3.

<!-- page: 18 -->
OPC 30000: 61131-3 Model for PLCs 14 V 1.02

||Table 6 – Common VariableType Attributes|
|---|---|
|**Attributes**|**Value**|
|Value|Optionally a server-specific default value can be provided.|
|ArrayDimensions|If the_ValueRank_ does not identify an array of a specific dimension (i.e._ValueRank_ <= 0) the<br>_ArrayDimensions_ can either be set to null or the_Attribute_ is missing. This behaviour is server-<br>specific.<br>If the_ValueRank_ specifies an array of a specific dimension (i.e._ValueRank_ > 0) then the<br>_ArrayDimensions_ _Attribute_ shall be specified in the table defining the_VariableType_.|

**3.4.3.5** **Methods**

For all _Methods_ specified in this specification, the _Attributes_ named in Table 7 shall be set as specified
in the table. The definitions for the _Attributes_ can be found in OPC 10000-3.

||Table 7 – Common Method Attributes|
|---|---|
|**Attributes**|**Value**|
|Executable|All_Methods_ defined in this specification shall be executable (_Executable_ _Attribute_ set to “True”),<br>unless it is defined differently in the_Method_ definition.|
|UserExecutable|The value of the_UserExecutable_ _Attribute_ is server-specific. It is assumed that all_Methods_ can<br>be executed by at least one user.|

**3.4.4** **Reference to IEC 61131-3 Definitions**

Referenced key words in this document like VAR_GLOBAL are defined in the IEC 61131-3
specification. See table delimiters and key words in the IEC 61131-3 for a complete list.

<!-- page: 19 -->
OPC 30000: 61131-3 Model for PLCs 15 V 1.02

**4** **General information to IEC 61131-3 and OPC UA**

**4.1** **Introduction to IEC 61131-3**

IEC 61131-3 is the first real endeavour to standardize programming languages for industrial
automation. With its worldwide support, it is independent of any single company.

IEC 61131-3 is the third part of the IEC 61131 family. This consists of: (1) General information, (2)
Equipment requirements and tests, (3) Programming languages, (4) User guidelines, (5)
Communications, (6) Safety, (7) Fuzzy control programming, and (8) Guidelines for the application
and implementation of programming languages.

IEC 61131-3 basically describes the Common Elements and Programming Languages.

**4.1.1** **Common Elements**

**4.1.1.1** **Data Typing**

Within the common elements, the data types are defined. Data typing prevents errors in an early stage.
It is used to define the type of any parameter used. This avoids for instance dividing a Date by an
Integer.

Common data types are Boolean, Integer, Real and Byte and Word, but also Date, Time_of_Day and
String. Based on these, one can define own personal data types, known as derived data types. In this
way one can define an analogue input channel as data type, and re-use this over and over again.

**4.1.1.2** **Ctrl Variables**

_Ctrl Variables_ are only assigned to explicit hardware addresses (e.g. input and outputs) in _Ctrl_
_Configurations_, _Ctrl Resources_ or _Ctrl Programs_ . In this way a high level of hardware independency is
created, supporting the reusability of the software.

The scopes of the _Ctrl Variables_ are normally limited to the organization unit in which they are declared,
e.g. local. This means that their names can be reused in other parts without any conflict, eliminating
another source of errors. If the _Ctrl Variables_ should have global scope, they have to be declared as
such (VAR_GLOBAL). _Ctrl Variables_ can be assigned an initial value at start up and cold restart, in
order to have the right setting.

**4.1.1.3** **Ctrl Configuration, Ctrl Resources and Ctrl Tasks**

These elements are integrated within the software model as defined in the standard (see below).

Ctrl Configuration

Ctrl Resource

Ctrl Resource

Ctrl Program

|Ctrl<br>FB|Ctrl<br>FB|
|---|---|
|Ctrl<br>FB||

**Figure 1 – Software Model**

|Ctrl<br>FB|Ctrl<br>FB|
|---|---|
|Ctrl<br>FB||

At the highest level, the entire software required to solve a particular control problem can be formulated
as a _Ctrl Configuration_ . A _Ctrl Configuration_ is specific to a particular type of control system, including
the arrangement of the hardware, i.e. processing resources, memory addresses for I/O channels and
system capabilities.

<!-- page: 20 -->
OPC 30000: 61131-3 Model for PLCs 16 V 1.02

Within a _Ctrl Configuration_ one can define one or more _Ctrl Resources_ . One can look at a _Ctrl Resource_
as a processing facility that is able to execute _Ctrl Programs_ .

Within a _Ctrl Resource_, one or more _Ctrl Tasks_ can be defined. _Ctrl Tasks_ control the execution of a
set of _Ctrl Programs_ and/or _Ctrl Function Blocks_ . These can either be executed periodically or upon
the occurrence of a specified trigger, such as the change of a _Ctrl Variable_ .

_Ctrl Programs_ are built from a number of different software elements written in any of the defined
programming languages. Typically, a _Ctrl Program_ consists of a network of _Ctrl Function_ s and _Ctrl_
_Function Blocks_, which are able to exchange data. _Ctrl Functions_ and _Ctrl Function Blocks_ are the
basic building blocks, containing a data structure and an algorithm.

**4.1.1.4** **Ctrl Program Organization Units**

Within IEC 61131-3, the _Ctrl Programs_, _Ctrl Function Blocks_ and _Ctrl Functions_ are called _Ctrl Program_
_Organization Units_, POUs.

**4.1.1.5** **Ctrl Functions**

IEC 61131-3 has defined standard _Ctrl Functions_ and user defined _Ctrl Functions_ . Standard _Ctrl_
_Functions_ are for instance ADD(addition), ABS(absolute), SQRT, SIN(sinus) and COS(cosinus). User
defined _Ctrl Functions_, once defined, can be used over and over again.

**4.1.1.6** **Ctrl Function Blocks**

_Ctrl Function Blocks_ are the equivalent to integrated circuits, representing a specialized control
function. They contain data as well as the algorithm, so they can keep track of the past (which is one
of the differences w.r.t. _Ctrl Functions_ ). They have a well-defined interface and hidden internals, like
an integrated circuit or black box. In this way they give a clear separation between different levels of
programmers, or maintenance people.

A temperature control loop, or PID, is an excellent example of a _Ctrl Function Block_ . Once defined, it
can be used over and over again, in the same _Ctrl Program_, different _Ctrl Programs_, or even different
projects. This makes them highly re-usable.

_Ctrl Function Blocks_ can be written in any of the languages, and in most cases even in “C”. This way
they can be defined by the user. Derived _Ctrl Function Blocks_ are based on the standard defined _Ctrl_
_Function Blocks_, but also completely new, customized _Ctrl Function Blocks_ are possible within the
standard: it just provides the framework.

The interfaces of _Ctrl Functions_ and _Ctrl Function Blocks_ are described in the same way.

**4.1.1.7** **Sequential Function Chart**

Within the standard Sequential Function Chart (SFC) is defined as a structuring tool. This means that
syntax and semantics have been defined, leaving no room for dialects. The language consists of a
textual and a graphical version.

**4.1.1.8** **Ctrl Programs**

A _Ctrl Program_ is a network of _Ctrl Functions_ and _Ctrl Function Blocks_ . A _Ctrl Program_ can be written
in any of the defined programming languages.

**4.1.2** **Programming Languages**

Within the standard four programming languages are defined. This means that their syntax and
semantics have been defined, leaving no room for dialects. The languages consist of textual and
graphical versions:

<!-- page: 21 -->
OPC 30000: 61131-3 Model for PLCs 17 V 1.02

Instruction List, IL (textual)

Structured Text, ST (textual)

Ladder Diagram, LD (graphical)

Function Block Diagram, FBD (graphical)

**4.2** **Introduction to OPC Unified Architecture**

**4.2.1** **What is OPC UA?**

OPC UA is an open and royalty free set of standards designed as a universal communication protocol.
While there are numerous communication solutions available, OPC UA has key advantages:

A state of art security model (see OPC 10000-2).

A fault tolerant communication protocol.

An information modelling framework that allows application developers to represent their data in a way
that makes sense to them.

OPC UA has a broad scope which delivers for economies of scale for application developers. This
means that a larger number of high-quality applications at a reasonable cost are available. When
combined with semantic models such as IEC61131-3, OPC UA makes it easier for end users to access
data via generic commercial applications.

The OPC UA model is scalable from small devices to ERP systems. OPC UA _Servers_ process
information locally and then provides that data in a consistent format to any application requesting
data - ERP, MES, PMS, Maintenance Systems, HMI, Smartphone or a standard Browser, for examples.
For a more complete overview see OPC 10000-1.

**4.2.2** **Basics of OPC UA**

As an open standard, OPC UA is based on standard internet technologies, like TCP/IP, HTTP, Web
Sockets.

As an extensible standard, OPC UA provides a set of _Services_ (see OPC 10000-4) and a basic
information model framework. This framework provides an easy manner for creating and exposing
vendor defined information in a standard way. More importantly all OPC UA _Clients_ are expected to
be able to discover and use vendor-defined information. This means OPC UA users can benefit from
the economies of scale that come with generic visualization and historian applications. This
specification is an example of an OPC UA _Information Model_ designed to meet the needs of developers
and users.

OPC UA _Clients_ can be any consumer of data from another device on the network to browser based
thin clients and ERP systems. The full scope of OPC UA applications is shown in Figure 2.

<!-- page: 22 -->
OPC 30000: 61131-3 Model for PLCs 18 V 1.02

**OPC**
**UA**
**Clients**

**Figure 2 – The Scope of OPC UA within an Enterprise**

OPC UA provides a robust and reliable communication infrastructure having mechanisms for handling
lost messages, failover, heartbeat, etc. With its binary encoded data, it offers a high-performing data
exchange solution. Security is built into OPC UA as security requirements become more and more
important especially since environments are connected to the office network or the internet and
attackers are starting to focus on automation systems.

**4.2.3** **Information modelling in OPC UA**

**4.2.3.1** **Concepts**

OPC UA provides a framework that can be used to represent complex information as _Objects_ in an
_AddressSpace_ which can be accessed with standard services. These _Objects_ consist of _Nodes_
connected by _References_ . Different classes of _Nodes_ convey different semantics. For example, a
_Variable Node_ represents a value that can be read or written. The _Variable Node_ has an associated
_DataType_ that can define the actual value, such as a string, float, structure etc. It can also describe
the _Variable_ value as a variant. A _Method Node_ represents a function that can be called. Every _Node_
has a number of _Attributes_ including a unique identifier called a _NodeId_ and non-localized name called
as _BrowseName_ . An _Object_ representing a ‘Reservation’ is shown in Figure 3.

<!-- page: 23 -->
OPC 30000: 61131-3 Model for PLCs 19 V 1.02

Object Nodes
convey semantics

and structure

Method Nodes
define complex

behaviors

Variable Nodes
provide access to data

**Figure 3 – A Basic Object in an OPC UA Address Space**

_Object_ and _Variable Nodes_ represent instances and they always reference a _TypeDefinition_
( _ObjectType_ or _VariableType_ ) _Node_ which describes their semantics and structure. Figure 4 illustrates
the relationship between an instance and its _TypeDefinition_ .

The type _Nodes_ are templates that define all of the children that can be present in an instance of the
type. In the example in Figure 4 the PersonType _ObjectType_ defines two children: First Name and Last
Name. All instances of PersonType are expected to have the same children with the same
_BrowseNames_ . Within a type the _BrowseNames_ uniquely identify the children. This means _Client_
applications can be designed to search for children based on the _BrowseNames_ from the type instead
of _NodeIds_ . This eliminates the need for manual reconfiguration of systems if a _Client_ uses types that
multiple _Servers_ implement.

OPC UA also supports the concept of sub-typing. This allows a modeller to take an existing type and
extend it. There are rules regarding sub-typing defined in OPC 10000-3, but in general they allow the
extension of a given type or the restriction of a _DataType_ . For example, the modeller may decide that
the existing _ObjectType_ in some cases needs an additional _Variable_ . The modeller can create a
subtype of the _ObjectType_ and add the _Variable_ . A _Client_ that is expecting the parent type can treat
the new type as if it was of the parent type. Regarding _DataTypes_, subtypes can only restrict. If a
_Variable_ is defined to have a numeric value, a sub type could restrict it to a float.

<!-- page: 24 -->
OPC 30000: 61131-3 Model for PLCs 20 V 1.02

|BaseObjectType||
|---|---|
|_BaseObjectType_|_aseObjectType_|
|_BaseObjectType_||

PersonType _PersonType_

ObjectType Nodes
are templates that
describe the structure

of an instance

Every Instance Node

has a
TypeDefinition Node
which defines its structure

Instances can

be extended

Structure and
semantics can

be inherited
from other types

Semantics: An instance of PersonType represents a human
Structure: An instance of PersonType has a First Name and a Last Name

**Figure 4 – The Relationship between Type Definitions and Instances**

_References_ allow _Nodes_ to be connected in ways that describe their relationships. All _References_ have
a _ReferenceType_ that specifies the semantics of the relationship. _References_ can be hierarchical or
non-hierarchical. Hierarchical references are used to create the structure of _Objects_ and _Variables_ .
Non-hierarchical are used to create arbitrary associations. Applications can define their own
_ReferenceType_ by creating subtypes of an existing _ReferenceType_ . Subtypes inherit the semantics of
the parent but may add additional restrictions. Figure 5 depicts several _References,_ connecting
different _Objects_ .

<!-- page: 25 -->
OPC 30000: 61131-3 Model for PLCs 21 V 1.02

Reference Types

can be created
from other reference types

They can be used to

show hierarchies
or just relationships

|Farmers<br>Organizes Organize<br>Joe Sa<br>Ow<br>Kenn||s<br>m<br>ns<br>el #2 Breeds||
|---|---|---|---|
|Joe<br>Sa<br>Organize<br>Organizes<br>Kenn<br>Ow<br>Farmers|Kenn|el #2||
|Joe<br>Sa<br>Organize<br>Organizes<br>Kenn<br>Ow<br>Farmers|Kenn|el #2|Breeds|

Fido

**Figure 5 – Examples of References between Objects**

The figures above use a notation that was developed for the OPC UA specification. The notation is
summarized in Figure 6. UML representations can also be used; however, the OPC UA notation is less
ambiguous because there is a direct mapping from the elements in the figures to _Nodes_ in the
_AddressSpace_ of an OPC UA _Server_ .

Instances

Types

Standard
References

e Na

HasSubtype

Symmetric

Reference

Asymmetric

Reference

Hierarchical

Reference

HasEventSource

HasComponent

HasProperty

HasTypeDefinition

**Figure 6 – The OPC UA Information Model Notation**

A complete description of the different types of Nodes and References can be found in OPC 10000-3
and the base structure is described in OPC 10000-5.

<!-- page: 26 -->
OPC 30000: 61131-3 Model for PLCs 22 V 1.02

OPC UA specification defines a very wide range of functionality in its basic information model. It is not
expected that all _Clients_ or _Servers_ support all functionality in the OPC UA specifications. OPC UA
includes the concept of _Profiles_, which segment the functionality into testable certifiable units. This
allows the definition of functional subsets (that are expected to be implemented) within a companion
specification. The _Profiles_ do not restrict functionality, but generate requirements for a minimum set
of functionalities (see OPC 10000-7)

**4.2.3.2** **Namespaces**

OPC UA allows information from many different sources to be combined into a single coherent
_AddressSpace_ . Namespaces are used to make this possible by eliminating naming and id conflicts
between information from different sources. Namespaces in OPC UA have a globally unique string
called a NamespaceUri and a locally unique integer called a NamespaceIndex. The NamespaceIndex
is only unique within the context of a _Session_ between an OPC UA _Client_ and an OPC UA _Server_ . The
_Services_ defined for OPC UA use the NamespaceIndex to specify the Namespace for qualified values.

There are two types of values in OPC UA that are qualified with Namespaces: NodeIds and
QualifiedNames. NodeIds are globally unique identifiers for _Nodes_ . This means the same _Node_ with
the same NodeId can appear in many _Servers_ . This, in turn, means Clients can have built in knowledge
of some _Nodes_ . OPC UA _Information Models_ generally define globally unique _NodeIds_ for the
_TypeDefinitions_ defined by the _Information Model_ .

QualifiedNames are non-localized names qualified with a Namespace. They are used for the
_BrowseNames_ of _Nodes_ and allow the same names to be used by different information models without
conflict. _TypeDefinitions_ are not allowed to have children with duplicate _BrowseNames_ ; however,
instances do not have that restriction.

**4.2.3.3** **Companion Specifications**

An OPC UA companion specification for an industry specific vertical market describes an _Information_
_Model_ by defining _ObjectTypes_, _VariableTypes_, _DataTypes_ and _ReferenceTypes_ that represent the
concepts used in the vertical market, and potentially also well-defined Objects as entry points into the
AddressSpace.

**4.2.3.4** **Introduction to OPC UA Devices**

The OPC 10000-100 specification is an extension of the overall OPC Unified Architecture specification
series and defines the information model associated with _Devices_ . The model is intended to provide a
unified view of _Devices_ irrespective of the underlying _Device_ protocols. Controllers are physical or
logical _Devices_ and the _Devices_ model is therefore used as base for the IEC 61131-3 information
model.

The _Devices_ information model specifies different _ObjectTypes_ and procedures used to represent
_Devices_ and related components like the communication infrastructure in an OPC UA _Address Space_ .
The main use cases are _Device_ configuration and diagnostic, but it allows a general and standardized
way for any kind of application to access _Device_ related information. The following examples illustrate
the concepts used in this specification. See OPC 10000-100 for the complete definition of the _Devices_
information model.

Figure 7 shows an example for a temperature controller represented as _Device Object_ . The component
_ParameterSet_ contains all _Variables_ describing the _Device_ . The component _MethodSet_ contains all
_Methods_ provided by the _Device_ . Both components are inherited from the _TopologyElementType_ which
is the root _Object_ type of the _Device Object_ type hierarchy. Objects of the type _FunctionalGroupType_
are used to group the _Parameters_ and Methods of the Device into logical groups. The
_FunctionalGroupType_ and the grouping concept are defined in OPC 10000-100 but the groups are
Device type specific i.e. the groups ProcessData and Configuration are defined by the
_TemperatureControllerType_ in this example.

<!-- page: 27 -->
OPC 30000: 61131-3 Model for PLCs 23 V 1.02

**Figure 7 – OPC UA Devices** **Example**

Another OPC 10000-100 concept used in this specification is described in Figure 8. The
_ConfigurableObjectType_ is used to provide a way to group subcomponents of a Device and to indicate
which types of subcomponents can be instantiated. The allowed types are referenced from the
_SupportedTypes_ folder. This information can be used by configuration clients to allow a user to select
the type to instantiate as subcomponent of the _Device_ .

**Figure 8 – OPC UA Devices** **Example**

The _SupportedTypes_ Folder can contain different subsets of _ObjectTypes_ for different instances of the
_ModularControlerType_ depending on their current configuration since the list contains only types that
can be instantiated for the current configuration. The example expects that only one CPU can be used
in the _ModularControlerType_ and this CPU is already configured. The _SupportedTypes_ Folder on the
_ModularControlerType_ contains all possible types including CPU types that can be used in the
_ModularControlerType_ .

<!-- page: 28 -->
OPC 30000: 61131-3 Model for PLCs 24 V 1.02

**4.3** **Introductory Example**

A simple example shall be used to explain how the above introduced OPC UA concepts are used to
represent elements in an OPC UA Server.

According to IEC 61131-3, _Ctrl Function Blocks_ consist of a name, _Ctrl Variables_ with associated data
types (input, output, internal), and a body containing the algorithm to be executed. These data are
represented by OPC UA _ObjectTypes_ derived from the _ObjectType_ _CtrlFunctionBlockType_ (see Figure
11).

To start, IEC 61131-3 requires a _Ctrl Function Block_ type declaration. Here an integer up-counter is
used which follows the standard counter _Ctrl Function Block_ . CTU_INT contains three input _Ctrl_
_Variables_ (CU – counter up, R – reset, PV – primary value), one local _Ctrl Variable_ (PVmax) and two
output _Ctrl Variables_ (Q, CV – counter value) with their respective data types. Furthermore, CTU_INT
has a body containing the algorithm to do the actual counting. The formal declaration of CTU_INT
using the Structured Text programming language is shown in Figure 9.

```
FUNCTION_BLOCK CTU_INT

VAR_INPUT

CU: BOOL;

R: BOOL;

PV: INT;

END_VAR

VAR

PVmax: INT := 32767;

END_VAR

VAR_OUTPUT

Q: BOOL;

CV: INT;

END_VAR

IF R THEN

CV := 0;

ELSIF CU AND (CV < PVmax) THEN

CV := CV + 1;

END_IF ;

Q := (CV >= PV);

END_FUNCTION_BLOCK

```

**Figure 9 –** _**Ctrl Function Block**_ **CTU_INT declaration**

<!-- page: 29 -->
OPC 30000: 61131-3 Model for PLCs 25 V 1.02

The OPC UA representation of CTU_INT is shown in Figure 11. The _ObjectType_ CTU_INT is a subtype
of the _ObjectType_ _CtrlFunctionBlockType_ . Its components are defined by instance declaration and
referenced by _HasInputVar_, _HasLocalVar_, and _HasOutputVar_ _References_ .

After declaration of CTU_INT it is instantiated twice (MyCounter, MyCounter2) and used within a _Ctrl_
_Program_ MyTestProgram shown in Figure 10. Signal and Signal 2 are counted, the _Ctrl Function Block_
output _Ctrl Variables_ are transferred to some temporary _Ctrl Variables_ but are not further processed
in this example.

```
PROGRAM MyTestProgram

VAR_INPUT

Signal: BOOL;

Signal2: BOOL;

END_VAR

VAR

MyCounter: CTU_INT;

MyCounter2: CTU_INT;

END_VAR

VAR_TEMP

QTemp: BOOL;

CVTemp: INT;

END_VAR

MyCounter(CU := Signal, R := FALSE, PV := 24);

QTemp := MyCounter.Q;

CVTemp := MyCounter.CV;

MyCounter2(CU := Signal2, R := FALSE, PV := 19);

QTemp := MyCounter2.Q;

CVTemp := MyCounter2.CV;

END_PROGRAM

```

**Figure 10 –** _**Ctrl Function Block**_ **MyCounter / MyCounter2 instantiation and usage**

The OPC UA representation of the _Objects_ MyCounter and MyCounter2 is shown in Figure 11. The
_Objects_ are instances of the _ObjectType_ CTU_INT which is indicated by the _HasTypeDefinition_
_References_ . The example specific _ObjectType_ CTU_INT is derived from the _ObjectType_

<!-- page: 30 -->
OPC 30000: 61131-3 Model for PLCs 26 V 1.02

_CtrlFunctionBlockType_ which is indicated by the _HasSubType_ _Reference_ . Current values at a certain
point in time are provided by the instances, e. g. the current counter value of MyCo unter equals 11.
The _Ctrl Program_ MyTestProgram is not represented in the figure.

Types CtrlFunctionBlockType HasSubtype CTU_INT CU Q HasInputVar HasOutputVar DataType = Boolean DataType = Boolean Value = FALSE Value = FALSE R CV DataType = Boolean DataType = Int16 Value = FALSE Has TypeHasLocalVar Value = 0 Definition PV PVmax DataType = Int16 DataType = Int16 Value = 0 Value = 32767 Instances MyCounter HasInputVar PV Value = 24 HasOutputVar R Value = FALSE CU Value = TRUE CV Value = 11 Q Value = FALSE MyCounter2 HasInputVar PV Value = 19 HasOutputVar R Value = FALSE CU Value = FALSE CV Value = 74 Q Value = TRUE PVmax Value = 32767 HasLocalVar PVmax Value = 32767 HasLocalVar

**Figure 11 – Introductory Example – OPC UA representation**

<!-- page: 31 -->
OPC 30000: 61131-3 Model for PLCs 27 V 1.02

**5** **Use cases**

The following use cases illustrate the usage of the information model. Not all necessary _Objects_ must
be realized within a concrete OPC UA Server.

Observation

Observation comprises reading and monitoring data of _Ctrl Configurations, Ctrl Resources, Ctrl Tasks,_
_Ctrl Programs, Ctrl Function Blocks, Ctrl Variables_, and their _ObjectTypes_ represented in the OPC UA
Server.

Example 1: In a brewery, several tanks of the same type are operated. They are controlled by the
same _Ctrl Function Block_ which is instantiated in the _Controller_ once for each tank. For developing the
visualization it is useful to create first a template for operating a tank, which is based on the tank
_CtrlFunctionBlockType_ provided by the OPC UA server. Then this template can be instantiated and
connected to the _Ctrl Function Block_ instances within the OPC UA server as often as required (reuse).

Example 2: In a brewery, the number of bottles produced in the current shift shall be presented on a
visualization panel. The bottles are counted by the _Controller_ and the result provided as an output _Ctrl_
_Variable_ of a _Ctrl Function Block_ . The visualization panel subscribes to the corresponding _Variable_ in
the OPC UA server, gets the current number of bottles delivered each time it is changing, and presents
it to the user.

Operation

Operation inherits the functionality of observation and extends it.

Operation comprises writing data of _Ctrl Variables_ represented in the OPC UA Server and execution
control of _Ctrl Programs_ and _Ctrl Function Blocks_ using _Ctrl Tasks_ represented in the OPC UA Server.

Example: In a brewery, several recipes are used to produce different kinds of beer. To choose the
recipe for the next batch, the number of that recipe is written from an HMI to an input _Ctrl Variable_ of
a _Ctrl Function Block_ via a corresponding _Variable_ in the OPC UA server _._ After this, the batch is started
using a _Ctrl Task_ in the OPC UA server which triggers the _Ctrl Function Block_ .

Engineering (Programming / Maintenance)

Engineering inherits the functionality of operation and extends it.

Engineering comprises writing of _Ctrl Configurations, Ctrl Resources, Ctrl Tasks, Ctrl Programs, Ctrl_
_Function Blocks, Ctrl Functions, Ctrl Variables_, and their _ObjectTypes_ into the OPC UA Server.

Example: The _Ctrl Program_ of a machine tool shall be updated via remote access (internet). This
download is done using programming software by writing the corresponding _Ctrl Program ObjectType_
into the OPC UA server while observing strict security (and safety) regulations.

Service

Service inherits the functionality of engineering and extends it.

Service comprises the carrying out of service specific functions, e. g. reading / writing of special data
and firmware updates.

The following Figure 12 shows the use case diagram.

<!-- page: 32 -->
OPC 30000: 61131-3 Model for PLCs
28
V 1.02

Actor
Observation
Operation
«extends»
Engineering
«extends»
Service
«extends»

Figure 12 – Use case diagram
6
IEC 61131-3 Information Model overview
Figure 13 depicts the main ObjectTypes of this specification and their relationships. The drawing is
not intended to be complete. For the sake of simplicity only a few components and relations were
captured so as to give a rough idea of the overall structure of the IEC 61131-3 Information Model.
OPC-UA
BaseVariableType
OPC UA Part 5
OPC-UA DI
Examples
IEC 61131-3 OPC-UA
CtrlProgramType
BaseObject Type
OPC UA Part 5
CPU_A100
CtrlTaskType
FolderType
OPC UA Part 5
Main
nInput
CtrlResourceType
CtrlFunctionBlockType
CtrlConfigurationType
PLC_Z345
FB_MotorControler
FB_MotorControler:
MotorControler1
fOutput
bLocal
bLocalMain
CPU_A100:
CPU1
CtrlProgramOrganizationUnitType
DeviceType
TopologyElement
Type
FunctionalGroupType
Configurable
ObjectType
FolderType:
SupportedTypes
BaseObjectType:
ParameterSet
ConfigurableComponentsType:
Resources
ConfigurableComponentsType:
Resources
FB_MotorControler:
MotorControler2
CPU_A100:
CPU2
Priority
BlockType

Figure 13 – OPC UA IEC 61131-3 ObjectTypes Overview

<!-- page: 33 -->
OPC 30000: 61131-3 Model for PLCs 29 V 1.02

The boxes in this drawing show the _ObjectTypes_ used in this specification as well as some elements
from other specifications that help understand the overall context. The upper grey box shows the OPC
UA core _ObjectTypes_ from which the OPC UA Device Integration Types are derived. The Device
Integration model and its Types in the second level are used as base for the _IEC 61131-3 ObjectTypes_ .
The grey box in the third level shows the _IEC 61131-3_ _ObjectTypes_ that this specification introduces.
The components of those _ObjectTypes_ are illustrated only in an abstract way in this overall picture.
The grey box in the lowest level represents examples of sub types defined by vendors or _Controller_
programmers.

Typically, the components of an _ObjectType_ are fixed and can be extended by subtyping. However,
since each _Object_ of an _ObjectType_ can be extended with additional components, this specification
allows extending the standard _ObjectTypes_ defined in this document with additional components.
Thereby, it is possible to express the additional information in the type definition that would already
be contained in each _Object_ . Some _ObjectTypes_ already provide entry points for server specific
extensions. However, it is not allowed to restrict the components of the standard _ObjectTypes_ defined
in this specification. An example of extending the _ObjectTypes_ is putting the standard _Property_
_NodeVersion_ defined in OPC 10000-3 into the _BaseObjectType_, stating that each _Object_ of the server
will provide a _NodeVersion_ .

It is not the objective to map all IEC 61131-3 constraints to the OPC UA Information Model, but to
define an OPC UA Information Model which is capable to hold at least all possible data of one or more
IEC 61131-3 compliant _Ctrl Configurations_ .

A _Ctrl Configuration_ compliant to IEC 61131-3 represents the special case of a complete engineered
_Controller_ with an OPC UA server providing access to all data of one or more IEC 61131-3 compliant
_Ctrl Configurations_ . In general, an OPC UA server may provide incomplete _Ctrl Configurations_, e.g.
during the engineering process or because not all data shall be accessed from outside.

Examples for _Object_ and _Variable_ instances of the vendor or controller programmer specific types are
shown in Figure 14. The _Root_ and the _Objects_ _Folder_ are _Nodes_ defined by OPC 10000-5. The _Objects_
_Folder_ is the main entry point for _Object_ instances.

<!-- page: 34 -->
OPC 30000: 61131-3 Model for PLCs 30 V 1.02

**Figure 14 – OPC UA IEC 61131-3 Object Instance Example**

**7** **OPC UA ObjectTypes**

**7.1** **CtrlConfigurationType ObjectType Definition**

**7.1.1** **Overview**

This _ObjectType_ defines the representation of a _Ctrl Configuration_ of a programmable _Controller_
system in an OPC UA _Address Space_ . It introduces _Objects_ to group _Ctrl_ _Resources_ and different
types of _Ctrl Variables_ . The _CtrlConfigurationType_ is derived from the _TopologyElementType_ defined
in OPC 10000-100. Figure 15 shows the _CtrlConfigurationType_ . It is formally defined in Table 8. The
dark grey nodes in the figure are examples and are not part of the _ObjectType_ definition.

<!-- page: 35 -->
OPC 30000: 61131-3 Model for PLCs 31 V 1.02

**Figure 15 –** _**CtrlConfigurationType**_ **Overview**

The _Ctrl Configuration_ type is formally defined in Table 8.

||Table 8 – CtrlConfigurationType Definition|||||
|---|---|---|---|---|---|
|**Attribute**|**Value**|||||
|BrowseName|CtrlConfigurationType|||||
|IsAbstract|False|||||
|**References**|**Node**<br>**Class**|**BrowseName**|**DataType**|**TypeDefinition**|**Modelling**<br>**Rule**|
|Subtype of the_TopologyElementType_ defined in OPC 10000-100, i.e. inheriting the InstanceDeclarations of that Node.||||||
|HasComponent|Object|2:MethodSet||BaseObjectType|Optional|
|HasComponent|Object|Resources||ConfigurableObjectType|Mandatory|
|HasComponent|Object|GlobalVars||FunctionalGroupType|Optional|
|HasComponent|Object|AccessVars||FunctionalGroupType|Optional|
|HasComponent|Object|ConfigVars||FunctionalGroupType|Optional|
|HasComponent|Object|Configuration||FunctionalGroupType|Optional|
|HasComponent|Object|Status||FunctionalGroupType|Optional|

The _CtrlConfigurationType ObjectType_ is a concrete type and can be used directly. It is recommended
to create subtypes for vendor or user specific configurations.

<!-- page: 36 -->
OPC 30000: 61131-3 Model for PLCs 32 V 1.02

_A concrete Ctrl Configuration_ type or instance may have _ParameterSet_, _Parameters_ and
_FunctionalGroup_ s as defined for the _TopologyElementType_ in OPC 10000-100.

The _MethodSet_ _Object_ is defined by the _TopologyElementType_ and is overwritten in the
_CtrlConfigurationType_ to add the _HasComponent References_ to the _Methods_ defined for the
_CtrlConfigurationType_ .

The _Object Resources_ is used to group _Ctrl Resources_ that are part of the _Ctrl Configuration_ . It uses
the concept of configurable _Objects_ defined OPC 10000-100. It contains _Objects_ of the type
_CtrlResourceType_ representing a _Ctrl Resource_ and a Folder with possible _Ctrl Resource_ types that
can be instantiated in the _Ctrl Configuration_ . For a complete configuration at least one resource is
necessary from an IEC 61131-3 point of view but not necessary from an OPC UA point of view.
Temporary, incomplete configurations are allowed, e.g. during a configuration process.

The _FunctionalGroup_ _GlobalVars_ contains the corresponding list of _Ctrl Variables_ declared by the key
word VAR_GLOBAL.

The _FunctionalGroup_ _AccessVars_ contains the corresponding list of _Ctrl Variables_ declared by the key
word VAR_ACCESS.

The _FunctionalGroup_ _ConfigVars_ contains the corresponding list of _Ctrl Variables_ declared by the key
word VAR_CONFIG.

The _FunctionalGroup_ _Configuration_ contains configuration _Variables_ and _Methods_ like start and stop.

The _FunctionalGroup_ _Status_ contains diagnostic and status information like system variables, status
variables or diagnostic codes.

Starting a _Ctrl Configuration_ causes the initialization of global _Ctrl Variables_ and the start of all _Ctrl_
_Resources_ . Stopping a _Ctrl Configuration_ stops all _Ctrl Resources_ .

**7.1.2** **Resources components**

The configurable _Object_ _Resources_ of the _CtrlConfigurationType_ is formally defined in Table 9.

||Table 9 – Components of the Resources Object||||
|---|---|---|---|---|
|**Attribute**|**Value**||||
|BrowseName|Resources||||
|**References**|**NodeClass**|**BrowseName**|**TypeDefinition**|**ModellingRule**|
|HasComponent|Object|<ResourceName>|_CtrlResourceType_|OptionalPlaceholder|

**7.1.3** **MethodSet components**

The _Methods_ available as parts of the _CtrlConfigurationType_ are formally defined in Table 10.

**Table 10 – Components of the** _**CtrlConfigurationType**_ _**MethodSet**_

|Attribute|Value||||
|---|---|---|---|---|
|BrowseName|MethodSet||||
|**References**|**Node**<br>**Class**|**BrowseName**|**Description**|**Modelling**<br>**Rule**|
|_Configuration FunctionalGroup _<br>The following components are also referenced from the_FunctionalGroup_ _Configuration_ using_Organizes_ _References_.|||||
|HasComponent|Method|Start|This Me_t_hod is used to start a_Ctrl Configuration_. <br>Only the browse name is defined for this_Method_. <br>The_Method_ parameters are vendor specific.|Optional|
|HasComponent|Method|Stop|This Me_t_hod is used to stop a_Ctrl Configuration_. <br>Only the browse name is defined for this_Method_. <br>The_Method_ parameters are vendor specific.|Optional|

**7.2** **CtrlResourceType ObjectType Definition**

**7.2.1** **Overview**

This _ObjectType_ defines the representation of a _Crtl Resources_ of a programmable _Controller_ system
in an OPC UA _Address Space_ . It introduces _Objects_ to group Configuration and Diagnostic capabilities,

<!-- page: 37 -->
OPC 30000: 61131-3 Model for PLCs 33 V 1.02

_GlobalVars_ and _Ctrl Programs_ executed under the control of _Tasks_ . The _CtrlResourceType_ is derived
from the _DeviceType_ defined in OPC 10000-100. Figure 16 shows the _CtrlResourceType_ . It is formally
defined in Table 11. The dark grey node in the figure is an example and is not part of the _ObjectType_
definition.

**Figure 16 –** _**CtrlResourceType**_ **Overview**

The _Ctrl_ _Resource_ _ObjectType_ is formally defined in Table 11.

||Table 11 – CtrlResourceType Definition|||||
|---|---|---|---|---|---|
|**Attribute**|**Value**|||||
|BrowseName|CtrlResourceType|||||
|IsAbstract|False|||||
|**References**|**NodeClass**|**BrowseName**|**DataType**|**TypeDefinition**|**ModellingRule**|
|Subtype of the_DeviceType_ defined in OPC 10000-100, i.e. inheriting the InstanceDeclarations of that Node.||||||
|HasComponent|Object|2:MethodSet||BaseObjectType|Optional|
|HasComponent|Object|Tasks||ConfigurableObjectType|Mandatory|
|HasComponent|Object|Programs||ConfigurableObjectType|Mandatory|
|HasComponent|Object|GlobalVars||FunctionalGroupType|Optional|
|HasComponent|Object|Configuration||FunctionalGroupType|Optional|
|HasComponent|Object|Status||FunctionalGroupType|Optional|

The _CtrlResourceType ObjectType_ is a concrete type and can be used directly. It is recommended to
create subtypes for vendor or user specific resources.

_A concrete Ctrl Resource_ type or instance may have _ParameterSet_, _Parameters_ and _FunctionalGroup_ s
as defined for the _TopologyElementType_ in OPC 10000-100.

<!-- page: 38 -->
OPC 30000: 61131-3 Model for PLCs 34 V 1.02

The _MethodSet_ _Object_ is defined by the _TopologyElementType_ and is overwritten in the
_CtrlResourceType_ to add the _HasComponent References_ to the _Methods_ defined for the
_CtrlResourceType_ .

The _Object Tasks_ is used to group _Ctrl Tasks_ that are part of the _Ctrl Resource_ . It uses the concept
of configurable _Objects_ defined OPC 10000-100. It contains _Objects_ of the type _CtrlTaskType_
representing a _Ctrl Resource_ and a Folder with possible _Ctrl Task_ types that can be instantiated in the
_Ctrl Resource_ .

The configurable _Object Programms_ is used to group _Ctrl Programs_ that are part of the _Ctrl Resource_ .
It contains _Objects_ of the type _CtrlTaskType_ representing a _Ctrl Resource_ and a Folder with possible
_Ctrl Program_ types that can be instantiated in the _Ctrl Resource_ .

The _FunctionalGroup_ _GlobalVars_ contains the corresponding list of _GlobalVars_ that may be accessed
in the programmable _Controller_ system within the scope of the _Ctrl Resource_ .

The _FunctionalGroup_ _Configuration_ contains configuration _Variables_ and _Methods_ like start and stop.

The _FunctionalGroup_ _Status_ contains diagnostic and status information like system variables, system
events or diagnostic codes.

**7.2.2** **Tasks components**

The configurable _Object_ _Tasks_ of the _CtrlResourceType_ is formally defined in Table 12.

||Table 12 – Components of the Tasks Object||||
|---|---|---|---|---|
|**Attribute**|**Value**||||
|BrowseName|Tasks||||
|**References**|**NodeClass**|**BrowseName**|**TypeDefinition**|**ModellingRule**|
|HasComponent|Object|<TaskName>|_CtrlTaskType_|OptionalPlaceholder|

**7.2.3** **Programs components**

The configurable _Object_ _Programs_ of the _CtrlResourceType_ is formally defined in Table 13.

||Table 13 – Components of the Programs Object||||
|---|---|---|---|---|
|**Attribute**|**Value**||||
|BrowseName|Programs||||
|**References**|**NodeClass**|**BrowseName**|**TypeDefinition**|**ModellingRule**|
|HasComponent|Object|<ProgramName>|_CtrlProgramType_|OptionalPlaceholder|

**7.2.4** **MethodSet components**

The _Methods_ available as parts of the _CtrlResourceType_ are formally defined in Table 14.

||Table 14 – Components of the CtrlResourceType MethodSet|||||
|---|---|---|---|---|---|
|**Attribute**|**Value**|||||
|BrowseNa<br>me|MethodSet|||||
|**References**||**NodeClass**|**BrowseName**|**Description**|**ModellingRule**|
|_Configuration FunctionalGroup _<br>The following components are also referenced from the_FunctionalGroup_ _Configuration_ using_Organizes_ _References_.||||||
|HasComponent||Method|Start|This Me_t_hod is used to start a_Ctrl Resource_. Only<br>the browse name is defined for this_Method_. The<br>_Method_ parameters are vendor specific.|Optional|
|HasComponent||Method|Stop|This Me_t_hod is used to stop a_Ctrl Resource_. Only<br>the browse name is defined for this_Method_. The<br>_Method_ parameters are vendor specific.|Optional|

**7.3** **CtrlProgramOrganizationUnitType ObjectType Definition**

This _ObjectType_ defines the representation of a _Ctrl_ _Program Organization Unit_ of a programmable
_Controller_ system in an OPC UA _Address Space_ . It defines how components of the _Ctrl_ _Program_
_Organization_ _Unit_ _like_ _Variables_ and _Ctrl_ _Function_ _Blocks_ are represented. The

<!-- page: 39 -->
OPC 30000: 61131-3 Model for PLCs 35 V 1.02

_CtrlProgramOrganizationUnitType_ is derived from the _BlockType_ defined in OPC 10000-100. Figure
17 shows the _CtrlProgramOrganizationUnitType_ . It is formally defined in Table 15.

**Figure 17 –** _**CtrlProgramOrganizationUnitType**_ **Overview**

The _Ctrl Program Organization Unit ObjectType_ is formally defined in Table 15.

||Table 15 – CtrlProgramOrganizationUnitType Definition|||||
|---|---|---|---|---|---|
|**Attribute**|**Value**|||||
|BrowseName|CtrlProgramOrganizationUnitType|||||
|IsAbstract|True|||||
|**References**|**NodeClass**|**BrowseName**|**DataType**|**TypeDefinition**|**ModellingRule**|
|Subtype of the_BlockType_ defined in**OPC 10000-100**, i.e. inheriting the InstanceDeclarations of that Node.||||||
|HasSubtype|ObjectType|CtrlProgramType|Defined in Clause 7.4|||
|HasSubtype|ObjectType|CtrlFunctionBlock<br>Type|Defined in Clause 7.5|||
|With|Object|<TaskName>||CtrlTaskType|OptionalPlaceholder|
|HasInputVar|Variable|<VarInputName>|BaseDataType|BaseDataVariableType|OptionalPlaceholder|
|HasOutputVar|Variable|<VarOutputName>|BaseDataType|BaseDataVariableType|OptionalPlaceholder|
|HasInOutVar|Variable|<VarInOutName>|BaseDataType|BaseDataVariableType|OptionalPlaceholder|
|HasLocalVar|Variable|<VarLocalName>|BaseDataType|BaseDataVariableType|OptionalPlaceholder|
|HasExternalVar|Variable|<VarExternalName>|BaseDataType|BaseDataVariableType|OptionalPlaceholder|
|HasLocalVar|Object|<BlockName>||CtrlFunctionBlockType|OptionalPlaceholder|
|HasComponent|Variable|Body|XmlElement|BaseDataVariableType|Optional|
|HasComponent|Object|<SFCName>||SFCType|OptionalPlaceholder|

The _CtrlProgramOrganizationUnitType ObjectType_ is abstract. It is the common base type for all _Ctrl_
_Program Organization Unit_ specific types.

The _With_ _Reference_ defined in 8.7 is used to reference the Ctrl Task that is used to execute the _Ctrl_
_Program Organization Unit_ .

<!-- page: 40 -->
OPC 30000: 61131-3 Model for PLCs 36 V 1.02

_Variables_ declared for a _Ctrl Program Organization Unit_ type are referenced with different subtypes of
the _HasComponent_ _Reference_ . The used _Reference_ type depends on the IEC 61131-3 variable
declaration keywords. The characteristics of the Variables like data type and access rights and their
mapping from IEC 61131-3 information and key words is defined in chapter 9. The name of the Variable
depends on the _Variable_ name in the _Ctrl Program Organization Unit_ .

Variables declared with the key word VAR_INPUT are referenced with _HasInputVar_ defined in 8.2.

Variables declared with the key word VAR_OUTPUT are referenced with _HasOutputVar_ defined in 8.3.

Variables declared with the key word VAR_IN_OUT are referenced with _HasInOutVar_ defined in 8.4.

Variables declared with the key word VAR are referenced with _HasLocalVar_ defined in 8.5.

Variables declared with the key word VAR_EXTERNAL are referenced with _HasExternalVar_ defined in
8.6.

_Ctrl Function Blocks_ declared with the key word VAR are referenced with _HasLocalVar_ defined in 8.5.
The name of the _Object_ depends on the name of the block in the _Ctrl Program Organization Unit_ .

The _Variable_ _Body_ contains the body of the _Ctrl Program Organisation Unit_ as _XmlElement_ .

Sequential function charts (SFC) declared in the _Ctrl Program Organisation Unit_ are represented as
Objects of the type _SFCType_ defined in chapter 7.7.

**7.4** **CtrlProgramType ObjectType Definition**

This _ObjectType_ defines the representation of a _Ctrl Program_ of a programmable _Controller_ system in
an OPC UA _Address Space_ . It is derived from _CtrlProgramOrganizationUnitType_ and introduces
additional Variables in addition to the components of the base type. Figure 18 shows the
_CtrlProgramType_ . It is formally defined in Table 16.

CtrlProgramOrganizationUnitType _CtrlProgramOrganizationUnitType_

_BaseDataVariableType:_

Program

CtrlProgramType _CtrlProgramType_

**Figure 18 –** _**CtrlProgramType**_ **Overview**

The _Ctrl_ _Program_ _ObjectType_ is formally defined in Table 16.

||Table 16 – CtrlProgramType Definition|||||
|---|---|---|---|---|---|
|**Attribute**|**Value**|||||
|BrowseName|CtrlProgramType|||||
|IsAbstract|True|||||
|**References**|**Node**<br>**Class**|**BrowseName**|**DataType**|**TypeDefinition**|**Modelling**<br>**Rule**|
|Subtype of the CtrlProgramOrganizationUnitType defined in 7.3, i.e. inheriting the InstanceDeclarations of that Node.||||||
|HasComponent|Variable|Program|Structure|BaseDataVariableType|Optional|

The _CtrlProgramType ObjectType_ is abstract. There will be no instances of a _CtrlProgramType_ itself,
but there will be instances of subtypes of this type like instances of vendor or user specific _Ctrl_
_Programs_ .

<!-- page: 41 -->
OPC 30000: 61131-3 Model for PLCs 37 V 1.02

The _Program_ _Variable_ component contains the complete _Ctrl Program_ data in a complex _Variable_ .

**7.5** **CtrlFunctionBlockType ObjectType Definition**

This _ObjectType_ defines the representation of a _Ctrl Function Blocks_ of a programmable _Controller_
system in an OPC UA _Address Space_ . It is derived from _CtrlProgramOrganizationUnitType_ and
introduces _Ctrl Function Block_ specific components in addition to the components of the base type.
Figure 19 shows the _CtrlFunctionBlockType_ . It is formally defined in Table 17.

**Figure 19 –** _**CtrlFunctionBlockType**_ **Overview**

The _CtrlFunctionBlock_ _ObjectType_ is formally defined in Table 17.

||Table 17 – CtrlFunctionBlockType Definition||||
|---|---|---|---|---|
|**Attribute**|**Value**||||
|BrowseName|CtrlFunctionBlockType||||
|IsAbstract|True||||
|**References**|**NodeClass**|**BrowseName**|**TypeDefinition**|**ModellingRule**|
|Inherit the_Properties_ and components of the CtrlProgramOrganizationUnitType|||||
|HasInputVar|Object|<FunctionBlockInputName>|CtrlFunctionBlockType|OptionalPlaceholder|
|HasOutputVar|Object|<FunctionBlockOutputName>|CtrlFunctionBlockType|OptionalPlaceholder|
|HasInOutVar|Object|<FunctionBlockInOutName>|CtrlFunctionBlockType|OptionalPlaceholder|
|HasComponent|Variable|FunctionBlock|BaseDataVariableType|Optional|

The _CtrlFunctionBlockType_ _ObjectType_ is abstract. There will be no instances of a
_CtrlFunctionBlockType_ itself, but there will be instances of subtypes of this type like instances of
vendor or user specific _Ctrl Function Blocks_ .

_Ctrl Function Block_ instances declared for a _Ctrl Function Block_ type are referenced with different
subtypes of the _HasComponent_ _Reference_ . The used _Reference_ type depends on the IEC 61131-3
declaration keywords. The name of the _Object_ depends on the name of the block in the _Ctrl Function_
_Block_ .

_Ctrl Function Block_ instances declared with the key word VAR_INPUT are referenced with _HasInputVar_
defined in 8.2.

_Ctrl Function Block_ instances declared with the key word VAR_OUTPUT are referenced with
_HasOutputVar_ defined in 8.3.

<!-- page: 42 -->
OPC 30000: 61131-3 Model for PLCs 38 V 1.02

_Ctrl Function Block_ instances declared with the key word VAR_IN_OUT are referenced with
_HasInOutVar_ defined in 8.4.

The _FunctionBlock_ _Variable_ component contains the complete _Ctrl_ _Function Block_ data in a complex
_Variable_ . The _DisplayName_ for the Variable is FunctionBlock.

**7.6** **CtrlTaskType ObjectType Definition**

This _ObjectType_ defines the representation of a _Ctrl Task_ of a programmable _Controller_ system in an
OPC UA _Address Space_ . It introduces Properties providing information about the _Ctrl Task_ . Figure 20
shows the _CtrlTaskType_ . It is formally defined in Table 18.

CtrlTaskType _CtrlTaskType_

**Figure 20 –** _**CtrlTaskType**_ **Overview**

The _Ctrl Task_ _ObjectType_ is formally defined in Table 18.

|||Table 18 – CtrlTaskType Definition|||||
|---|---|---|---|---|---|---|
|**Attribute**||**Value**|||||
|BrowseName||CtrlTaskType|||||
|IsAbstract||False|||||
|**References**|**Node**<br>**Class**||**BrowseName**|**DataType**|**TypeDefinition**|**Modelling**<br>**Rule**|
|Subtype of the_BaseObjectType_ defined in OPC 10000-5, i.e. inheriting the InstanceDeclarations of that Node.|||||||
|HasProperty|Variable||Priority|UInt32|PropertyType|Mandatory|
|HasProperty|Variable||Interval|String|PropertyType|Optional|
|HasProperty|Variable||Single|String|PropertyType|Optional|

The _Priority Property_ indicates the scheduling priority of the associated _Ctrl Program Organization Unit_ .

The _Interval Property_ indicates the periodical scheduling of the associated _Ctrl Program Organization_
_Unit_ at the specified interval _._

The _Single Property_ indicates a single scheduling of the associated _Ctrl Program Organization Unit_ at
each rising edge.

<!-- page: 43 -->
OPC 30000: 61131-3 Model for PLCs 39 V 1.02

**7.7** **SFCType ObjectType Definition**

The SFC _ObjectType_ is formally defined in Table 19. This type is a container for Sequential Function
Chart (SFC) related information. The representation of this information is vendor specific. Future
versions of this specification may define standard representations.

|||Table 19 – SFCType Definition|||||
|---|---|---|---|---|---|---|
|**Attribute**||**Value**|||||
|BrowseName||SFCType|||||
|IsAbstract||False|||||
|**References**|**Node**<br>**Class**||**BrowseName**|**DataType**|**TypeDefinition**|**Modelling**<br>**Rule**|
|Subtype of the_BaseObjectType_ defined in OPC 10000-5, i.e. inheriting the InstanceDeclarations of that Node.|||||||

**8** **Reference Types**

**8.1** **General**

Figure 21 depicts the main _ReferenceTypes_ of this specification and their relationship.

OPC-UA References HirarcicalReferences NonHierarchicalReferences Aggregates Organizes HasComponent _With_ _HasInputVar_ _HasLocalVar_ _HasInOutVar_ _HasOutputVar_ _HasExternalVar_

**Figure 21 – Reference Types Overview**

The upper grey box shows the OPC UA core _ReferenceTypes_ from which the _IEC 61131-3_
_ReferenceTypes_ are derived. The grey box in the second level shows the _IEC 61131-3_
_ReferenceTypes_ that this specification introduces.

**8.2** **HasInputVar**

This _ReferenceType_ is a subtype of the _HasComponent_ _ReferenceType_ defined in OPC 10000-5. Its
representation in the _AddressSpace_ is specified in Table 20.

<!-- page: 44 -->
OPC 30000: 61131-3 Model for PLCs 40 V 1.02

||Table 20 – HasInputVar ReferenceType|||
|---|---|---|---|
|**Attributes**|**Value**|||
|BrowseName|HasInputVar|||
|InverseName|InputVarOf|||
|Symmetric|False|||
|IsAbstract|False|||
|**References**|**NodeClass**|**BrowseName**|**Comment**|
|Subtype of HasComponent Reference_Type_ defined in OPC 10000-5||||

The _HasInputVar ReferenceType_ is a concrete _ReferenceType_ and can be used directly.

The semantic of this _ReferenceType_ is to reference components of a _Ctrl Program Organization Unit_
declared with the key word VAR_INPUT.

The _SourceNode_ of _References_ of this type shall be a subtype of _CtrlProgramOrganizationUnitType_
or an instance of one of its subtypes.

The _TargetNode_ of this _ReferenceType_ shall be a _Variable_ or an _Object_ of the _ObjectType_
_CtrlFunctionBlockType_ or one of its subtypes.

**8.3** **HasOutputVar**

This _ReferenceType_ is a subtype of the _HasComponent_ _ReferenceType_ defined in OPC 10000-5. Its
representation in the _AddressSpace_ is specified in Table 21.

||Table 21 – HasOutputVar ReferenceType|||
|---|---|---|---|
|**Attributes**|**Value**|||
|BrowseName|HasOutputVar|||
|InverseName|OutputVarOf|||
|Symmetric|False|||
|IsAbstract|False|||
|**References**|**NodeClass**|**BrowseName**|**Comment**|
|Subtype of HasComponent Reference_Type_ defined in OPC 10000-5||||

The _HasOutputVar ReferenceType_ is a concrete _ReferenceType_ and can be used directly.

The semantic of this _ReferenceType_ is to reference components of a _Ctrl Program Organization Unit_
declared with the key word VAR_OUTPUT.

The _SourceNode_ of _References_ of this type shall be a subtype of _CtrlProgramOrganizationUnitType_
or an instance of one of its subtypes.

The _TargetNode_ of this _ReferenceType_ shall be a _Variable_ or an _Object_ of the _ObjectType_
_CtrlFunctionBlockType_ or one of its subtypes.

**8.4** **HasInOutVar**

This _ReferenceType_ is a subtype of the _HasComponent_ _ReferenceType_ defined in OPC 10000-5. Its
representation in the _AddressSpace_ is specified in Table 22.

||Table 22 – HasInOutVar ReferenceType|||
|---|---|---|---|
|**Attributes**|**Value**|||
|BrowseName|HasInOutVar|||
|InverseName|InOutVarOf|||
|Symmetric|False|||
|IsAbstract|False|||
|**References**|**NodeClass**|**BrowseName**|**Comment**|
|Subtype of HasComponent Reference_Type_ defined in OPC 10000-5||||

The _HasInOutVar ReferenceType_ is a concrete _ReferenceType_ and can be used directly.

<!-- page: 45 -->
OPC 30000: 61131-3 Model for PLCs 41 V 1.02

The semantic of this _ReferenceType_ is to reference components of a _Ctrl Program Organization Unit_
declared with the key word VAR_INOUTPUT.

The _SourceNode_ of _References_ of this type shall be a subtype of _CtrlProgramOrganizationUnitType_
or an instance of one of its subtypes.

The _TargetNode_ of this _ReferenceType_ shall be a _Variable_ or an _Object_ of the ObjectType
_CtrlFunctionBlockType_ or one of its subtypes.

**8.5** **HasLocalVar**

This _ReferenceType_ is a subtype of the _HasComponent_ _ReferenceType_ defined in OPC 10000-5. Its
representation in the _AddressSpace_ is specified in Table 23.

||Table 23 – HasLocalVar ReferenceType|||
|---|---|---|---|
|**Attributes**|**Value**|||
|BrowseName|HasLocalVar|||
|InverseName|LocalVarOf|||
|Symmetric|False|||
|IsAbstract|False|||
|**References**|**NodeClass**|**BrowseName**|**Comment**|
|Subtype of HasComponent Reference_Type_ defined in OPC 10000-5||||

The _HasLocalVar ReferenceType_ is a concrete _ReferenceType_ and can be used directly.

The semantic of this _ReferenceType_ is to reference components of a _Ctrl Program Organization Unit_
declared with the key word VAR.

The _SourceNode_ of _References_ of this type shall be a subtype of _CtrlProgramOrganizationUnitType_
or an instance of one of its subtypes.

The _TargetNode_ of this _ReferenceType_ shall be a _Variable_ or an _Object_ of the _ObjectType_
_CtrlFunctionBlockType_ or one of its subtypes.

**8.6** **HasExternalVar**

This _ReferenceType_ is a subtype of the _Organizes_ _ReferenceType_ defined in OPC 10000-5. Its
representation in the _AddressSpace_ is specified in Table 24.

||Table 24 – HasExternalVar ReferenceType|||
|---|---|---|---|
|**Attributes**|**Value**|||
|BrowseName|HasExternalVar|||
|InverseName|ExternalVarOf|||
|Symmetric|False|||
|IsAbstract|False|||
|**References**|**NodeClass**|**BrowseName**|**Comment**|
|Subtype of Organizes Reference_Type_ defined in OPC 10000-5||||

The _HasExternalVar ReferenceType_ is a concrete _ReferenceType_ and can be used directly.

The semantic of this _ReferenceType_ is to reference components of a _Ctrl Program Organization Unit_
declared with the key word VAR_EXTERNAL.

The _SourceNode_ of _References_ of this type shall be a subtype of _CtrlProgramOrganizationUnitType_
or an instance of one of its subtypes.

The _TargetNode_ of this _ReferenceType_ shall be a _Variable_ or an _Object_ of the _ObjectType_
_CtrlFunctionBlockType_ or one of its subtypes.

**8.7** **With**

This _ReferenceType_ is a subtype of the _NonHierarchicalReferences_ _ReferenceType_ defined in OPC
10000-5. Its representation in the _AddressSpace_ is specified in Table 25.

<!-- page: 46 -->
OPC 30000: 61131-3 Model for PLCs 42 V 1.02

||Table 25 – With ReferenceType|||
|---|---|---|---|
|**Attributes**|**Value**|||
|BrowseName|With|||
|InverseName|Executes|||
|Symmetric|False|||
|IsAbstract|False|||
|**References**|**NodeClass**|**BrowseName**|**Comment**|
|Subtype of NonHierarchicalReferences Reference_Type_ defined in OPC 10000-5||||

The _With ReferenceType_ is a concrete _ReferenceType_ and can be used directly.

The semantic of this _ReferenceType_ is to reference the _Ctrl Task_ that executes a _Ctrl Program_
_Organization Unit_ .

The _SourceNode_ of _References_ of this type shall be an Object of the _ObjectType_
_CtrlProgramOrganizationUnitType_ or an instance of one of its subtypes.

The _TargetNode_ of this _ReferenceType_ shall be an _Object_ of the _ObjectType_ _CtrlTaskType_ or one of
its subtypes.

**9** **Definition of Ctrl Variable Attributes and Properties**

**9.1** **Common Attributes**

The common _Attributes_ of _OPC UA Address Space Nodes_ and their mapping from IEC 61131-3 are
defined in Table 26.

|||Table 26 –|Common Node Attributes|
|---|---|---|---|
|**Attribute**|**Use**|**DataType**|**Description**|
|NodeId|Mandatory|NodeId|The_NodeId_ is a unique identifier for a_Node_ in an_OPC UA Address_<br>_Space_. The identifier is server specific and its format is not defined in<br>this specification.|
|NodeClass|Mandatory|NodeClass|The_NodeClass_ is Variable for all_Ctrl Variables_.|
|BrowseName|Mandatory|QualifiedName|The_BrowseName_ is a_QualifiedName_ composed of a name string and a<br>namespace index. It is used to create paths that can be passed to the<br>_TranslateBrowsePathsToNodeIds Service_ to get the_NodeId_ of a<br>_Variable Node_. This is typically used to get the NodeId of Variable in an<br>_Object_ instance based on the path known from the_Object_ type. The<br>_BrowseName_ is not used to display the name of the_Node_.<br>The name part is generated from the_Ctrl Variable_ name.<br>The namespace part depends of the scope where the Variable is<br>defined. Chapter 12.5 describes the handling of namespaces.|
|DisplayName|Mandatory|LocalizedText|The_DisplayName_ is a LocalizedText used by clients to display the name<br>of a Node. It is composed of a localized text part and a LocaleId<br>identifying the language of the text.<br>The_DisplayName_ is server specific if the server supports localization of<br>_Variable_ names.<br>The_DisplayName_ is composed of the_Ctrl Variable_ name and an empty<br>_LocaleId_ string if the server does not support localization.|
|Description|Optional|LocalizedText|The optional Description shall describe the meaning of the Node using a<br>localized text.<br>The_Description_ may correspond to the element_Documentation_ of the<br>element_Variable_ in PLCopen XML.|
|WriteMask|Optional|UInt32|The_WriteMask_ provides the optional information which attributes of the<br>_Node_ can be written by a client. This excludes the_Value Attribute_ where<br>the access is described by the_AccessLevel Attribute_. <br>The value of this Attribute is server specific.<br>Servers only supporting the use cases_Observation_ and_Operation_ are<br>typically setting this_Attribute_ to 0 or are not providing this optional<br>_Attribute_. <br>Servers supporting also the use cases_Engineering_ and_Service_ may<br>allow clients to change_Node Attributes_.|
|UserWriteMask|Optional|UInt32|The user specific settings for the_WriteMask_.|

<!-- page: 47 -->
OPC 30000: 61131-3 Model for PLCs 43 V 1.02

**9.2** **DataType**

**9.2.1** **Mapping of elementary data types**

The mapping of IEC 61131-3 elementary data types to OPC UA data types is formally defined in Table
27. The OPC UA built in data types are used for the wire representation of the data type. Additional
PLCopen specific OPC UA data type definitions are used to provide the special semantic if necessary.

**Table 27 – Mapping IEC 61131-3 elementary data types to OPC UA built in data types**

|No.|IEC 61131-3<br>elementary data types<br>(Keyword / Description)|DataType<br>NodeID|OPC UA<br>built in data<br>types|PLCopen<br>specific OPC<br>UA simple<br>data type<br>definitions|Comment|
|---|---|---|---|---|---|
|1|BOOL / Boolean|---|Boolean (UA:1)|-|A one bit value (true or false).|
|2|SINT / Short integer|---|SByte (UA:2)|-|An 8 bit signed integer value.|
|3|INT / Integer|---|Int16 (UA:4)|-|A 16 bit signed integer value.|
|4|DINT|---|Int32 (UA:6)|-|A 32 bit signed integer value.|
|5|LINT / Long integer|---|Int64 (UA:8)|-|A 64 bit signed integer value.|
|6|USINT / Unsigned short integer|---|Byte (UA:3)|-|An 8 bit unsigned integer value.|
|7|UINT / Unsinged integer|---|UInt16 (UA:5)|-|A 16 bit unsigned integer value.|
|8|UDINT / Unsigned double|---|UInt32 (UA:7)|-|A 32 bit unsigned integer value.|
|9|ULINT / Unsigned long integer|---|UInt64 (UA:9)|-|A 64 bit unsigned integer value.|
|10|REAL / Real numbers|---|Float (UA:10)|-|OPC UA definition: An IEEE-754 single precision<br>(32 bit) floating point value.<br>IEC 61131-3 definition: Real (32 bit) with a range of<br>values as defined in IEC 60559 for the basic single<br>width floating-point format.<br>Both standards are identical.|
|11|LREAL / Long reals|---|Double (UA:11)|-|OPC UA definition: An IEEE-754 double precision<br>(64 bit) floating point value.<br>IEC 61131-3 definition: Long real (64 bit) with a<br>range of values as defined in IEC 60559 for the<br>basic double width floating-point format.<br>Both standards are identical.|
|12a|TIME / Duration|x:3005|Int64 (UA:8)|TIME|The OPC UA simple data type TIME/Duration is<br>derived from the built-in data type Int64. It describes<br>that the type is used as interval of time in<br>milliseconds. The range of valid values is vendor<br>specific.|
|12b|LTIME / Duration|x:3006|Int64 (UA:8)|LTIME|The PLCopen simple data type LTIME is derived<br>from the build in data type Int64. It describes that<br>the type is used as interval of time in nanoseconds.<br>The valid range is LT#-<br>106751d23h47m16s854ms775us808ns to<br>LT#+106751d23h47m16s854ms775us807ns. The<br>representation contains information for days (d),<br>hours (h), minutes (m), seconds (s) milliseconds<br>(ms), microseconds (us) and nanoseconds (ns).|
|13a|DATE / Date (only)|x:3007|DateTime<br>(UA:13)|DATE|The PLC open specific OPC UA simple data type<br>DATE is derived from the built-in data type<br>DateTime. It describes that the type is used as a<br>date only.|
|13b|LDATE / Long date (only)|X:3014|Int64 (UA:8)|LDATE|The PLCopen specific OPC UA simple data type<br>LDATE is derived from the built-in data type Int64. It<br>describes that the type is used as date only. The<br>interval is nanoseconds since 1970-01-01.|
|14a|TOD<br>Time of day (only)|x:3008|UInt32 (UA:7)|TOD|TOD (TIME_OF_DAY) stores number of<br>milliseconds since the beginning of the day:<br>TOD#00:00:00.000 to TOD#23:59:59.999.|
|14b|LTOD<br>(Time of day)|x:3009|Int64 (UA:8)|LTOD|LTOD (LTIME_OF_DAY) stores the number of<br>nanoseconds since the beginning of the day:<br>LTOD#00:00:00.000000000 to<br>LTOD#23:59:59.999999999.|
|15a|DT<br>Date and time of day|x:3010|DateTime<br>(UA:13)|DT|The range and resolution of this type is vendor<br>specific.|

<!-- page: 48 -->
OPC 30000: 61131-3 Model for PLCs 44 V 1.02

|15b|LDT<br>Date and time of day|x:3015|Int64 (UA:8)|LDT|The PLCopen specific OPC UA Simple datatype<br>LDT is derived from the build in data type Int64. It<br>describes the number of nanoseconds elapsed<br>since 1970-01-01-00:00:00|
|---|---|---|---|---|---|
|16a|STRING<br>variable-length single-byte<br>character string|x:3013|String (UA:12)|STRING|The PLC open specific OPC UA simple data type<br>STRING is derived from the built-in data type String.<br>It describes that the type is used as a variable-<br>length single-byte character string.|
|16b|WSTRING<br>variable-length double-byte<br>character string|---|String (UA:12)|-|OPC UA definition: A sequence of UTF8 characters.<br>IEC 61131-3 definition: Variable-length double-byte<br>character string|
|17a|CHAR<br>single-byte character|x:3011|Byte (UA:3)|CHAR|The PLC open specific OPC UA simple data type<br>CHAR is derived from the built-in data type Byte. It<br>describes that the type is used as single-byte<br>character|
|17b|WCHAR<br>double-byte character|x:3012|UInt16|WCHAR|The PLC open specific OPC UA simple data type<br>WCHAR is derived from the built-in data type<br>UInt16. It describes that the type is used as double-<br>byte character.|
|18|BYTE<br>Bit string of length 8|x:3001|Byte|BYTE|The PLC open specific OPC UA simple data type<br>BYTE is derived from the built-in data type Byte. It<br>describes that the type is used as bit string of length<br>8.|
|19|WORD<br>Bit string of length 16|x:3002|UInt16|WORD|The PLC open specific OPC UA simple data type<br>WORD is derived from the built-in data type UInt16.<br>It describes that the type is used as bit string of<br>length 16|
|20|DWORD<br>Bit string of length 32|x:3003<br>|UInt32|DWORD|The PLC open specific OPC UA simple data type<br>DWORD is derived from the built-in data type<br>UInt32. It describes that the type is used as bit string<br>of length 32|
|21|LWORD<br>Bit string of length 64|x:3004|UInt64|LWORD|The PLC open specific OPC UA simple data type<br>LWORD is derived from the built-in data type<br>UInt64. It describes that the type is used as bit string<br>of length 64|

**9.2.2** **Mapping of generic data types**

The mapping of IEC 61131-3 generic data types to OPC UA data types is formally defined in Table 28.
Since the generic data type should not be used in user-declared Ctrl Program Organization Units, this
mapping definition is defined for completeness but is normally not used in an OPC UA AddressSpace.

**Table 28 – Mapping IEC 61131-3 generic data types to OPC UA data types**

|IEC 61131-3 generic data<br>types|OPC UA data<br>types|Description|
|---|---|---|
|ANY|BaseDataType|This abstract OPC UA_DataType_defines a value that can have any valid<br>OPC UA_DataType_.|
|ANY_DERIVED|BaseDataType||
|ANY_ELEMENTARY|BaseDataType||
|ANY_MAGNITUDE|BaseDataType||
|ANY_NUM|Number|This abstract OPC UA_DataType_defines a number value that can have any<br>of the OPC UA Number subtypes.|
|ANY_REAL|Number||
|ANY_INT|Number||
|ANY_BIT|Number||
|ANY_STRING|String|This OPC UA Built-in DataType defines a Unicode character string that<br>should exclude control characters that are not whitespaces (0x00 - 0x08,<br>0x0E-0x1F or 0x7F).|
|ANY_DATE|DateTime|This OPC UA_Built-in DataType_defines a Gregorian calendar date. It is a 64-<br>bit signed integer which represents the number of 100 nanosecond intervals<br>since January 1, 1601.|

**9.2.3** **Mapping of derived data types**

**9.2.3.1** **Mapping of enumerated data types**

Both OPC UA and IEC 61131-3 allow the definition of enumerations on a data type or on a variable
instance.

<!-- page: 49 -->
OPC 30000: 61131-3 Model for PLCs 45 V 1.02

In OPC UA the enumerated data types are defined as subtypes of Enumeration. The data has an
_EnumStrings Property_ that contains the possible string values. The value is transferred as integer on
the wire where the integer defines the index into the _EnumStrings_ array. The index is zero based and
has no gaps. Another option is to provide the possible string values in the _Property EnumValues_ . This
option is used if individual integer values are assigned to the string. The used option depends o n the
way the string enumeration is defined in the _Controller_ program. If integer values are assigned to the
string values the _Property EnumValues_ is used to represent the enumeration values. If the integer
value is zero based and has no gaps the _EnumStrings Property_ should be used since the processing
on the client side is more efficient.

The definition on a variable instance is using the MultiStateDiscreteType Variable Type which defines
also the _EnumStrings_ or the _EnumValues Property_ containing the enumeration values as string array.

Example for an enumerated data type declaration in IEC 61131-3:

```
TYPE

ANALOG_SIGNAL_TYPE : (SINGLE_ENDED, DIFFERENTIAL) ;

END_TYPE

```

Example for use of an enumeration in a _Ctrl Variable_ instantiation in IEC 61131-3:

```
VAR

Y : (Red, Yellow, Green) ;

END_VAR

```

The IEC 61131-3 enumeration data type declaration is mapped to an OPC UA Enumeration data type.
The representation in the address space is formally defined in Table 29.

**Table 29 – Enumeration Data Type Definition**

|References|Node<br>Class|BrowseName|DataType|TypeDefinition|Modelling<br>Rule|
|---|---|---|---|---|---|
|Subtype of the Enumeration defined in OPC 10000-5 i.e. inheriting the InstanceDeclarations of that Node.||||||
|HasProperty|Variable|EnumString|String [ ]|PropertyType|Optional|
|HasProperty|Variable|EnumValues|EnumValueDataType [ ]|PropertyType|Optional|

The Property _EnumString_ is defined in OPC 10000-5

The _Property_ _EnumValues_ is defined in OPC 10000-5.

The IEC 61131-3 enumeration in a _Ctrl Variable_ declaration is mapped to a MultiStateDiscreteType
Variable Type defined in OPC 10000-8.

**9.2.3.2** **Mapping of subrange data types**

IEC 61131-3 defines the subrange for all integer data types (ANY_INT) which excludes real values.

OPC UA has no standard concept to limit the range on the data type.

Example for a subrange data type declaration in IEC 61131-3:

```
TYPE

ANALOG_DATA : INT (-4095..4095) ;

END_TYPE

```

Example for use of a subrange in a _Ctrl Variable_ instantiation in IEC 61131-3:

```
VAR

Z : SINT (5..95) ;

```

<!-- page: 50 -->
OPC 30000: 61131-3 Model for PLCs 46 V 1.02

```
END_VAR

```

The IEC 61131-3 subrange is mapped to two OPC UA properties defined in Table 30.

**Table 30 – Subrange Property Definition**

|References|Node<br>Class|BrowseName|DataType|TypeDefinition|Modelling<br>Rule|
|---|---|---|---|---|---|
|Instance of any Variable Type or a Data Type Node.||||||
|HasProperty|Variable|SubrangeMin|Number|PropertyType|Mandatory|
|HasProperty|Variable|SubrangeMax|Number|PropertyType|Mandatory|

The Property SubrangeMin contains the lower bound of the subrange. The data type depends on the
elementary data type used for the subrange.

The Property SubrangeMax contains the upper bound of the subrange. The data type depends on the
elementary data type used for the subrange.

The IEC 61131-3 subrange data type is mapped to an OPC UA number data type derived from the
corresponding elementary data types defined in Table 27. The data type has the two Properties defined
in Table 30. The IEC example in this chapter is mapped to an OPC UA data type with the name
ANALOG_DATA which is a subtype of Int16.

The IEC 61131-3 subrange in a _Ctrl Variable_ declaration is mapped to the two Properties defined in
Table 30. The Properties are children of the OPC UA Variable representing the _Ctrl Variable_ .

**9.2.3.3** **Mapping of array data types**

OPC UA provides the information if a value is an array in the Variable Attributes ValueRank and
ArrayDimensions. Every data type can be exposed as array. Arrays can have multiple dimensions.
The dimension is defined through the Attribute ValueRank. Arrays can have variable or fixed lengths.
The length of each dimension is defined by the Attribute ArrayDimensions. The array index starts with
zero.

IEC 61131-3 allows the declaration of array data types with one or multiple dimensions and an index
range instead of a length.

OPC UA has no standard concept for defining special array data types or exposing index ranges.

Example for an array data type declaration in IEC 61131-3:

```
TYPE

ANALOG_16_INPUT_DATA : ARRAY [1..16] OF INT ;

END_TYPE

```

Example for use of an array in a _Ctrl Variable_ instantiation in IEC 61131-3:

```
VAR

MyArray : ARRAY [1..16] OF INT;

END_VAR

```

The IEC 61131-3 array data type is mapped to three OPC UA properties defined in Table 31.

**Table 31 – Array Data Type Property Definition**

|References|NodeClass|BrowseName|DataType|TypeDefinition|ModellingR<br>ule|
|---|---|---|---|---|---|
|Instance of any_VariableType_ or a_DataType_ Node.||||||
|HasProperty|Variable|Dimensions|UInt32|PropertyType|Mandatory|
|HasProperty|Variable|IndexMin|Int32 [ ]|PropertyType|Mandatory|
|HasProperty|Variable|IndexMax|Int32 [ ]|PropertyType|Mandatory|

<!-- page: 51 -->
OPC 30000: 61131-3 Model for PLCs 47 V 1.02

The Property Dimensions contains the number of dimensions of the array.

The Property IndexMin contains an array of lower bounds, one for each array dimension.

The Property IndexMax contains an array of upper bounds, one for each array dimension.

The IEC 61131-3 array data type is mapped to an OPC UA data type derived from the corresponding
elementary data types defined in Table 27. The data type has the two Properties defined in Table 31.
The IEC example in this chapter is mapped to an OPC UA data type with the name
ANALOG_16_INPUT_DATA which is a subtype of Int16.

The IEC 61131-3 array in a _Ctrl Variable_ declaration is mapped to the two Properties defined in Table
31. The Properties are children of the OPC UA Variable representing the _Ctrl Variable_ .

**9.2.3.4** **Mapping of structure data types**

IEC 61131-3 structure data types are mapped as subtypes of the OPC UA DataType Structure. OPC
UA servers must explicitly describe how structured DataTypes are encoded / decoded and provide this
information to the client which is using it while reading / writing structure data.

The following example of an IEC 61131-3 structure data type declaration (using Structured Text) will
be used for further illustrations. This structure data type comprises three structure elements of different
elementary data types.

```
TYPE ExampleIEC611313Structure:
STRUCT
IntStructureElement: INT;
RealStructureElement: REAL;
BoolStructureElement: BOOL;
END_STRUCT;
END_TYPE

```

**9.2.3.4.1** **Deprecated Mapping of structure data types**

The following Figure 22 shows the deprecated mapping of the above example. This mapping is
deprecated since it is deprecated in OPC UA V1.04.

<!-- page: 52 -->
OPC 30000: 61131-3 Model for PLCs 48 V 1.02

**Figure 22 – Deprecated Mapping of structure data types**

Ctrl servers must support the binary encoding (“Default Binary”). Additionally, other encodings may be
provided (not shown in above figure). A Server may provide, for backward compatibility, the
deprecated DataTypeDictionary Variable describing all necessary DataTypes. Each DataType is
represented by a DataTypeDescription Variable. Optionally, a Property DictionaryFragment may be
available, allowing clients not to read the complete DataTypeDictionary in order to get the information
about only a single DataType (not shown in above figure).

**9.2.3.4.2** **Mapping of structure data types**

**Figure 23 – Mapping of structure data types**

Ctrl servers shall support the binary encoding (“Default Binary”). Additionally, other encodings may be
provided (not shown in above figure). Since OPC UA V1.04 a structured DataType provides the new
attribute DataTypeDefinition. This attribute is defined in OPC 10000-6 – F.12. Implementations shall
use this new attribute instead of the deprecated DataTypeDictionary.

A Server provides on a structured DataType Node the DataTypeDefinition attribute describing all
elements and their order in this structure.

<!-- page: 53 -->
OPC 30000: 61131-3 Model for PLCs 49 V 1.02

The Value of the DataTypeDefinition Attribute for a DataType Node describing
ExampleIEC611313Structure is shown in Table 32.

**Table 32 – Value of the DataTypeDefinition**

|Name|Type|Description|
|---|---|---|
|defaultEncodingId|NodeId|NodeId of the “ExampleIEC611313Structure_Encoding_DefaultBinary” Node.|
|baseDataType|NodeId|“i=22” [Structure]|
|structureType|StructureType|Structure_0 [Structure without optional fields]|
|fields [0]|StructureField||
|name|String|“IntStructureElement”|
|description|LocalizedText|Description of IntStructureElement|
|dataType|NodeId|“i=4” [Int16]|
|valueRank|Int32|-1 (Scalar)|
|isOptional|Boolean|False|
|fields [1]|StructureField||
|Name|String|“RealStructureElement“|
|Description|LocalizedText|Description of RealStructureElement|
|dataType|NodeId|“i=10” [Float]|
|valueRank|Int32|-1 (Scalar)|
|isOptional|Boolean|false|
|fields [2]|StructureField||
|name|String|“BoolStructureElement“|
|description|LocalizedText|Description of BoolStructureElement|
|dataType|NodeId|“i=1” [Boolean]|
|valueRank|Int32|-1 (Scalar)|
|isOptional|Boolean|false|

**9.2.3.4.3** **Structure and VariableType**

It is strongly recommended for Ctrl servers to provide additionally the structured data as a set of sub
variables (components of the variable) providing the structure as several separated values. This allows
clients that do not support complex data to access the scalar values. The following Figure 24 shows
an example (instances based on the above type descriptions).

**Figure 24 – Mapping of structure data types to Variable components**

If a structure element is not an elementary data type, it has to be divided again into sub variables.

It is recommended that Ctrl servers do support complex data. If a server does not support complex
data it provides only sub variables for structure variables. The structured variable would be a Folder
object in this case.

<!-- page: 54 -->
OPC 30000: 61131-3 Model for PLCs 50 V 1.02

**9.3** **Variable specific Node Attributes**

**9.3.1** **General**

The _Variable_ specific _Attributes_ of _OPC UA Address Space Nodes_ and their mapping from IEC 611313 are defined in Table 33.

**Table 33 – Variable Node Attributes**

|Attribute|Use|DataType|Description|
|---|---|---|---|
|Value|Mandatory|Defined by<br>DataType|The most recent value of the_Variable_ that the server has. Its data type is<br>defined by the_DataType, ValueRank_and_ ArrayDimension_ Attribute.|
|DataType|Mandatory|NodeId|The_DataType_ of the_Variable Value_. It defines the type specific content of<br>the Value together with the_ValueRank_ and the_ArrayDimension Attributes_, <br>The mapping is defined in 9.2.|
|ValueRank|Mandatory|Int32|This_Attribute_indicates whether the_Value_of the_Variable_is an<br>array and how many dimensions the array has.<br>_Ctrl Variables_ declared as scalar type have the_ValueRank_ -1.<br>_Ctrl Variables_ declared with the key word ARRAY OF have a_ValueRank_ <br>that indicates the number of dimension of the array declared for the_Ctrl_<br>_Variable_.|
|ArrayDimensions|Optional|UInt32[]|This_Attribute_ specifies the length of each dimension for an array value.<br>The_Attribute_ is intended to describe the capability of the_Variable_, not the<br>current size.<br>The dimension entries have the length defined with the key word<br>ARRAY OF.|
|AccessLevel|Mandatory|Byte|The AccessLevel Attribute is used to indicate how the Value of a_Variable_ <br>can be accessed (read/write) and if it contains current and/or historic data.<br>The handling of access to historic data is server specific and is not part of<br>this specification.<br>The mapping of the read and write access part of the_AccessLevel_ is<br>defined in 9.3.2|
|UserAccessLevel|Mandatory|Byte|The user specific settings for the_AccessLevel_.|
|MinimumSampling<br>Interval|Optional|Duration|The_MinimumSamplingInterval_ _Attribute_ indicates how “current” the_Value_ <br>of the_Variable_ will be kept. It specifies (in milliseconds) how fast the server<br>can reasonably sample the value for changes.<br>A MinimumSamplingInterval of 0 indicates that the server is to monitor the<br>item continuously.<br>A MinimumSamplingInterval of -1 means indeterminate.<br>The value of this Attribute is server specific.|
|Historizing|Mandatory|Boolean|Indicates if the server is currently collecting history for the_Variable Value_. <br>The support of value history is server specific.|

**9.3.2** **Access Level**

If the IEC attribute CONSTANT is set, the Access Level shall be read only.

The IEC standard does not define a key word to set the Access Level for a Ctrl Variable. The
configuration in a programming system is vendor specific but it is recommended to provide a
configuration option for the OPC UA Access Level.

When using the PLCopen XML format the AccessLevel shall be provided in PLCopen XML _Additional_
_Data_ in the XML element _addData_ using the XML element UaAccessLevel as part of the XML element
representing the variable. The value is a bit mask where the first bit indicates the read access and the
second bit indicates the write access.

**9.4** **Variable Properties**

**9.4.1** **IEC Ctrl Variable Keywords**

The IEC 61131-3 key word mapping to OPC UA _Properties_ is formally defined in Table 34.

**Table 34 – IEC 61131-3 Variable Key Word Property Definition**

|References|NodeClass|BrowseName|DataType|TypeDefinition|ModellingRule|
|---|---|---|---|---|---|
|Instance of any Variable Type.||||||
|HasProperty|Variable|RETAIN|Boolean|PropertyType|Optional|
|HasProperty|Variable|NON_RETAIN|Boolean|PropertyType|Optional|
|HasProperty|Variable|CONSTANT|Boolean|PropertyType|Optional|
|HasProperty|Variable|AT|String|PropertyType|Optional|

<!-- page: 55 -->
OPC 30000: 61131-3 Model for PLCs 51 V 1.02

The _Property_ RETAIN indicates if the RETAIN key word is set for the _Ctrl Variable_ . It provides an
explicit declaration of “warm start” behaviour of the _Ctrl Variable_ (and _Ctrl Function Blocks_ and _Ctrl_
_Programs_ ).

The _Property_ NON_RETAIN indicates if the NON_RETAIN key word is set for the _Ctrl Variable_ . It
provides an explicit declaration of “warm start” behaviour of the _Ctrl Variable_ (and _Ctrl Function Blocks_
and _Ctrl Programs_ ).

The _Property_ CONSTANT indicates if the CONSTANT key word is set for the _Ctrl Variable_ . It provides
a declaration of a fixed value for the _Ctrl Variable_ . The _Ctrl Variable_ cannot be modified.

The _Property_ AT contains the location assignment to the _Ctrl Variable_ as string if the AT key word is
set for the _Ctrl Variable_ .

**9.4.2** **Configuration of OPC UA defined Properties**

The IEC standard does not define key words to configure information like the value range or the
engineering unit for a _Ctrl Variable_ . The configuration in a programming system is vendor specific but
this specification defines the export format in the PLCopen XML _Additional Data_ in the XML element
_addData_ .

The _InstrumentRange Property_ defined in OPC 10000-8 shall be provided in the XML element
_UaInstrumentRange_ as part of the XML element representing the _Ctrl Variable_ . The attributes of the
XML element are formally defined in Table 35.

**Table 35 – Range XML attributes**

|Name|Type|Use|Default|
|---|---|---|---|
|Low|double|required||
|High|double|required||

The _EURange Property_ defined in OPC 10000-8 shall be provided in the XML element _UaEURange_ as
part of the XML element representing the _Ctrl Variable_ . The attributes of the XML element are formally
defined in Table 35.

The _EngineeringUnits_ _Property_ defined in OPC 10000-8 shall be provided in the XML element
_UaEngineeringUnits_ as part of the XML element representing the _Ctrl Variable_ .

**10** **Objects used to organise the AddressSpace structure**

**10.1 DeviceSet as entry point for engineering applications (Mandatory)**

The full object component hierarchy based on _Object Types_ defined in this specification shall be
provided as components of the _DeviceSet_ _Object_ defined in OPC 10000-100. Figure 25 provides an
example for such a component hierarchy.

The _DeviceSet_ _Object_ is typically used as entry point by a UA client in the use cases _Engineering_ and
_Service_ .

<!-- page: 56 -->
OPC 30000: 61131-3 Model for PLCs 52 V 1.02

**Figure 25 – DeviceSet as entry point for engineering applications**

**10.2 CtrlTypes Folder for server specific Object Types (Mandatory)**

The server specific _ObjectTypes_ like vendor specific _Ctrl Configuration_ types or user specific _Ctrl_
_Function Block_ types can be found by a UA client by following the type hierarchy.

To provide UA clients all relevant server specific types in one place, the _Ctrl Function Block_ types shall
be referenced directly or indirectly from the _CtrlTypes_ _Folder Object_ using _Organizes References_ .
Other types like _Ctrl Resources_ or _Ctrl Program_ types may be included in addition. The CtrlTypes node
is formally defined in Table 36

**Table 36 – CtrlTypes definition**

|References|Node<br>Class|BrowseName|TypeDefinition|Description|
|---|---|---|---|---|
|Organized by the ObjectType Folder defined in OPC 10000-5|||||
|HasTypeDefinition|ObjectType|Folder|||
|Organizes|Object|<Server specific>|FolderType|Optional server specific additional structuring<br>of the type information building to a type<br>catalogue|
|Organizes|ObjectType|<Server specific>||Server specific Object Types|

The server may provide additional Folder objects below the _CtrlTypes Object_ to organize the types.
This can be used to create a library structure like in the example in Figure 26.

<!-- page: 57 -->
OPC 30000: 61131-3 Model for PLCs 53 V 1.02

|CtrlProgramOrganizationUnitType||
|---|---|
|_CtrlProgramOrganizationUnitType_|_trlProgramOrganizationUnitType_|
|_CtrlProgramOrganizationUnitType_||

**Figure 26 – CtrlTypes Folder used to structure POU types**

**10.3 Entry point for Observation and Operation (Examples)**

The entry point for UA client for the use cases _Observation_ and _Operation_ is the _Objects_ _Folder_ . One
typical entry point is a list of _Objects_ representing _Ctrl Resources_ . Additional _Folders Objects_ used to
structure the _Ctrl Resources_ into a hierarchy are server specific. Such an example is shown in Figure
27.

<!-- page: 58 -->
OPC 30000: 61131-3 Model for PLCs
54
V 1.02

FolderType:
Objects
FolderType:
Root
Organizes
PLC_Z345:
PLC1
Organizes
CPU_A100:
CPU1
FolderType:
GlobalVars
nGlobal1
nGlobal2
Main:
Main1
FB_MotorControler:
Motor1
nInput
HasInputVar
fOutput
HasOutputVar
bLocal
HasLocalVar
bLocalMain
HasLocalVar
BaseObjectType:
DeviceSet
ConfigurableObjectType:
Resources
ConfigurableObjectType:
Programs
Organizes

Figure 27 – Browse entry point for Operation with Ctrl Resource
Servers that want to hide some of the components of a Ctrl Resources can create a Folder Object
representing the Ctrl Resources and can use Organizes References to reference only the components
of the Ctrl Resources that should be visible in this part of the hierarchy. Such an example is shown in
Figure 28.
FolderType:
Objects
FolderType:
Root
Organizes
PLC_Z345:
PLC1
Organizes
CPU_A100:
CPU1
FolderType:
GlobalVars
nGlobal1
nGlobal2
Main:
Main1
FB_MotorControler:
Motor1
nInput
HasInputVar
fOutput
HasOutputVar
bLocal
HasLocalVar
bLocalMain
HasLocalVar
BaseObjectType:
DeviceSet
ConfigurableObjectType:
Resources
ConfigurableObjectType:
Programs
Organizes
FolderType:
PLC1_CPU2
Organizes

<!-- page: 59 -->
OPC 30000: 61131-3 Model for PLCs 55 V 1.02

**Figure 28 – Browse entry point for Operation with simplified Folder**

**11** **System Architecture**

**11.1 General**

This chapter describes typical system architectures where this specification can be applied. Figure 29
shows a possible configuration where OPC UA based interfaces are involved.

**Figure 29 – System Architecture**

**11.2 Embedded OPC UA Server**

Embedded OPC UA servers are directly integrated into a _Controller_ providing _Ctrl Program_ and _Ctrl_
_Function Block_ _Objects_ . Such a server allows direct access to information from a _Controller_ using the
OPC UA protocol on the wire. Other embedded applications like HMI acting as OPC UA clients can
access the information from _Controllers_ directly without the need of a PC.

**11.3 PC based OPC UA Server**

OPC UA servers running on a PC platform are capable of providing access to multiple _Controllers_ .
They are providing full type information for _Ctrl Resource_, _Ctrl Program and Ctrl Function Block_ _Objects_ .
The communication to the _Controllers_ may use OPC UA or a proprietary protocol on the wire.

**11.4 PC based OPC UA Server with engineering capabilities**

In addition to PC based OPC UA servers, this type of server includes access to the engineering system
for the _Controllers_ allowing access to the configuration for the use cases _Engineering_ and _Service_ .

**12** **Profiles and Namespaces**

**12.1 Namespace Metadata**

Table 37 defines the namespace metadata for this specification. The _Object_ is used to provide version
information for the namespace and an indication about static _Nodes_ . Static _Nodes_ are identical for all
_Attributes_ in all _Servers_, including the _Value Attribute_ . See Part5 for more details.

The information is provided as _Object_ of type _NamespaceMetadataType_ . This _Object_ is a component
of the _Namespaces_ _Object_ that is part of the _Server Object_ . The _NamespaceMetadataType ObjectType_
and its _Properties_ are defined in OPC 10000-5.

The version information is also provided as part of the ModelTableEntry in the UANodeSet XML file.
The UANodeSet XML schema is defined in OPC 10000-6.

<!-- page: 60 -->
OPC 30000: 61131-3 Model for PLCs 56 V 1.02

**Table 37 – NamespaceMetadata Object for this Specification**

|Attribute||Value|||
|---|---|---|---|---|
|BrowseName||http://PLCopen.org/OpcUa/IEC61131-3/|||
|**References**|**BrowseName**||**DataType**|**Value**|
|HasProperty|NamespaceUri||String|http://PLCopen.org/OpcUa/IEC61131-3/|
|HasProperty|NamespaceVersion||String|1.02|
|HasProperty|NamespacePublicationDate||DateTime|2020-11-25|
|HasProperty|IsNamespaceSubset||Boolean|Vendor-specific|
|HasProperty|StaticNodeIdTypes||IdType[]|{Numeric}|
|HasProperty|StaticNumericNodeIdRange||NumericRange[]||
|HasProperty|StaticStringNodeIdPattern||String||

**12.2 Conformance Units and Profiles**

This chapter defines the corresponding _Profiles_ and _Conformance Units_ for the OPC UA Information
Model for IEC61131-3. _Profiles_ are named groupings of _Conformance Units_ . _Facets_ are _Profiles_ that
will be combined with other _Profiles_ to define the complete functionality of an OPC UA _Server_ or _Client._

**12.3 Server Facets**

The following tables specify the _Facets_ available for _Servers_ that implement the IEC 61131-3
Information Model companion specification.

Table 38 defines _Conformance Units_ included in the minimum needed facet. It requires the support for
profile _BaseDevice Server Facet_ defined in OPC 10000-100. It is used together with the _Embedded_
_2017 UA Server_ profile or the _Standard 2017 UA Server_ profile defined in OPC 10000-7.

A server supporting all data types including complex data types must support the _ComplexType Server_
_Facet_ defined in OPC 10000-7.

**Table 38 –** _**Controller Operation Server Facet**_ **Definition**

|Conformance Unit|Description|Optional/<br>Mandatory|
|---|---|---|
|Ctrl DeviceSet|Support the full component hirarchy with_Ctrl Configuration_, _Ctrl_<br>_Resource_, _Ctrl Program_ and_Ctrl FunctionBlock_ below the DeviceSet<br>Object defined in**OPC 10000-100**.|M|
|Ctrl Configuration|Support vendor defined_Ctrl Configuration_ object types and object<br>instances.|M|
|Ctrl Resource|Support vendor defined_Ctrl Resource_ object types and object instances|M|
|Ctrl Program|Support user defined_Ctrl Program_ object types and object instances.|M|
|Ctrl FunctionBlock|Support user defined_Ctrl FunctionBlock_ object types and object<br>instances.|M|
|Ctrl Task|Support of_Ctrl Task_ objects.|O|
|Ctrl References|Support of reference types specified in the IEC 61131-3 Information<br>Model companion standard.|O|
|**Profile**|||
|BaseDevice_Server_Facet (defined in**OPC 10000-100**)||M|

Table 39 defines a facet for the support of the engineering information defined in the IEC 61131-3
Information Model. The _Controller Engineering Server Facet_ requires the _Controller Operation Server_
_Facet_ .

**Table 39 –** _**Controller Engineering Server Facet**_ **Definition**

|Conformance Unit|Description|Optional/<br>Mandatory|
|---|---|---|
|Ctrl Engineering Data|Support to provide all engineering data defined in this specification like<br>properties describing data types.|M|
|Ctrl<br>Engineering<br>Change|Support of engineering data changes through OPC UA|O|
|Ctrl Type Creation|Support of type node creation through_NodeManagement_ Services to<br>create_Ctrl Program Organization Unit_ declarations.|O|
|**Profile**|||
|Controller Operation Server Facet||M|

<!-- page: 61 -->
OPC 30000: 61131-3 Model for PLCs 57 V 1.02

**12.4 Client Facets**

The following tables specify the _Facets_ available for _Clients_ that implement the IEC61131-3
Information Model companion specification.

Table 40 defines a facet available for _Clients_ that implement the IEC 61131-3 Information Model
standard. Servers implementing the _Controller Engineering Server Facet_ may use this facet to restrict
the engineering features to clients supporting this _Client_ facet.

**Table 40 –** _**Controller Engineering Client Facet**_ **Definition**

|Conformance Unit|Description|Optional/<br>Mandatory|
|---|---|---|
|Ctrl Client Information<br>Model|Consume objects that conform to the types specified in the IEC 61131-3<br>Information Model companion standard.|M|
|Ctrl Client Engineering<br>Data|Consume engineering data defined in the IEC 61131-3 Information Model<br>companion standard like properties describing data types.|M|
|Ctrl Client Engineering<br>Change|Use engineering data changes through OPC UA|O|
|Ctrl Type Creation|Use type node creation through_NodeManagement_ Services to create_Ctrl_<br>_Program Organization Unit_ declarations.|O|
|**Profile**|||

**12.5 Handling of OPC UA Namespaces**

Namespaces are used by OPC UA to create unique identifiers across different naming authorities. The
_Attributes_ _NodeId_ and _BrowseName_ are identifiers. A _Node_ in the UA _AddressSpace_ is unambiguously
identified using a _NodeId_ . Unlike _NodeIds_, the _BrowseName_ cannot be used to unambiguously identify
a _Node_ . Different _Nodes_ may have the same _BrowseName_ . They are used to build a browse path
between two _Nodes_ or to define a standard _Property_ .

_Servers_ may often choose to use the same namespace for the _NodeId_ and the _BrowseName_ . However,
if they want to provide a standard _Property_, its _BrowseName_ shall have the namespace of the
standards body although the namespace of the _NodeId_ reflects something else, for example the
_EngineeringUnits_ _Property_ . Another example shown in Figure 30 is the ParameterSet and the
GlobalVars object components of a Ctrl Resource instance. The ParameterSet node BrowseName
shall use the OPC DI namespace and the GlobalVars node BrowseName shall use the namespace
defined by this specification. All _NodeIds_ of _Nodes_ not defined in this specification shall not use the
standard namespaces and are typically using the same namespace like the _Ctrl Resource_ object
instance, for example local server.

Table 41 provides a list of mandatory and optional namespaces used in a _Controller Server_ .

**Table 41 – Namespaces used in a Controller Server**

|NamespaceURI|Description|Use|
|---|---|---|
|http://opcfoundation.org/UA/|Namespace for_NodeIds_ and_BrowseNames_ defined in the OPC<br>UA specification. This namespace shall have namespace index<br>0.|Mandatory|
|Local Server URI|Namespace for nodes defined in the local server. This may<br>include types and instances used in a_Ctrl Resource_ <br>represented by the server. This namespace shall have<br>namespace index 1.|Mandatory|
|http://opcfoundation.org/UA/DI/|Namespace for_NodeIds_ and_BrowseNames_ defined in**OPC**<br>**10000-100**. The namespace index is server specific.|Mandatory|
|http://PLCopen.org/OpcUa/IEC61131-<br>3/|Namespace for_NodeIds_ and_BrowseNames_ defined in this<br>specification. The namespace index is server specific.|Mandatory|
|http://PLCopen.org/OpcUa/IEC61131-<br>3/FB/|A server may provide IEC or PLCopen defined_Ctrl Function_<br>_Block_ libraries.|Optional|
|User defined types and instances in a<br>Ctrl Resource|A server that provides access to different_Ctrl Resources_ may<br>provide a separate namespace for each_Ctrl Resources_ if it is<br>required to create unique identifiers across_Ctrl Resources_.|Optional|
|Vendor specific types|A server may provide vendor specific types like types derived<br>from_Ctrl Configuration_ or_Ctrl Resource_ in a vendor specific<br>namespace.|Optional|
|Global user defined library|A server may provide global user defined_Ctrl Function Block_ <br>libraries in a user specific namespace.|Optional|

<!-- page: 62 -->
OPC 30000: 61131-3 Model for PLCs 58 V 1.02

Figure 30 shows an example for the use of namespaces in NodeIds and BrowseNames.

|CtrlResourceType FunctionalGroup:<br>GlobalVars<br>Attribute<br>NodeId = 3:1002 Attribute<br>BrowseName = 3:CtrlResourceType NodeId = 3:5018<br>BrowseName = 3:GlobalVars<br>HasSubtype<br>FolderType:<br>VendorCtrlResourceType<br>Objects<br>Attribute<br>Attribute<br>NodeId = 4:MyCtrlResourceType<br>NodeId = 0:85<br>BrowseName = 4:MyCtrlResourceType<br>BrowseName = 0:Objects<br>VendorCtrlResourceType:<br>Organizes HasTypeDefinition<br>MyCtrlResource<br>Attribute<br>Has NodeId = 4:MyResource Has<br>Component BrowseName = 4:MyResource Component<br>BaseObjectType: FunctionalGroup:<br>ParameterSet GlobalVars<br>Attribute Attribute<br>NodeId = 4:MyCtrlResource.ParameterSet NodeId = 4:MyCtrlResource.GlobalVars<br>BrowseName = 2:ParameterSet BrowseName = 3:GlobalVars|FunctionalGroup:<br>GlobalVars|
|---|---|
|VendorCtrlResourceType:<br>MyCtrlResource<br>Attribute<br>NodeId = 4:MyResource<br>BrowseName = 4:MyResource<br>Has<br>Component<br>Has<br>Component<br>Organizes<br>_CtrlResourceType_<br>Attribute<br>NodeId = 3:1002<br>BrowseName = 3:CtrlResourceType<br>_VendorCtrlResourceType_<br>Attribute<br>NodeId = 4:MyCtrlResourceType<br>BrowseName = 4:MyCtrlResourceType<br>HasSubtype<br>HasTypeDefinition<br>FolderType:<br>Objects<br>Attribute<br>NodeId = 0:85<br>BrowseName = 0:Objects<br>BaseObjectType:<br>ParameterSet<br>Attribute<br>NodeId = 4:MyCtrlResource.ParameterSet<br>BrowseName = 2:ParameterSet<br>FunctionalGroup:<br>GlobalVars<br>Attribute<br>NodeId = 4:MyCtrlResource.GlobalVars<br>BrowseName = 3:GlobalVars<br>FunctionalGroup:<br>GlobalVars<br>Attribute<br>NodeId = 3:5018<br>BrowseName = 3:GlobalVars|Attribute<br>NodeId = 3:5018<br>BrowseName = 3:GlobalVars|

Index Namespace
0     http://opcfoundation.org/UA/
1     http://192.168.2.65/ControllerServer
2     http://opcfoundation.org/UA/DI/
3     http://PLCopen.org/OpcUa/IEC61131-3/
4     http://vendor.com/ControllerServer/MyCtrlResource

**Figure 30 – Example for the use of namespaces in NodeIds and BrowseNames**

Table 42 provides a list of namespaces and their index used for _BrowseNames_ in this specification.
The default namespace of this specification is not listed since all _BrowseNames_ without prefix use this
default namespace.

**Table 42 – Namespaces used in this specification**

|NamespaceURI|Namespace Index|Example|
|---|---|---|
|http://opcfoundation.org/UA/|0|0:EngineeringUnits|
|http://opcfoundation.org/UA/DI/|2|2:DeviceRevision|

<!-- page: 63 -->
OPC 30000: 61131-3 Model for PLCs 59 V 1.02

**Annex A (normative): IEC 61131-3 Namespace and mappings**

**A.1** **Namespace and identifiers for IEC 61131-3 Information Model**

This appendix defines the numeric identifiers for all of the numeric _NodeIds_ defined in this specification.
The identifiers are specified in a CSV file with the following syntax:

```
<SymbolName>, <Identifier>, <NodeClass>

```

Where the _SymbolName_ is either the _BrowseName_ of a _Type Node_ or the _BrowsePath_ for an _Instance_
_Node_ that appears in the specification and the _Identifier_ is the numeric value for the _NodeId_ .

The _BrowsePath_ for an _Instance Node_ is constructed by appending the _BrowseName_ of the instance
_Node_ to the _BrowseName_ for the containing instance or type. An underscore character is used to
separate each _BrowseName_ in the path. Let’s take for example, the _CtrlConfigurationType_ _ObjectType_
_Node_ which has the _ParameterSet Object_ . The **Name** for the _ParameterSet InstanceDeclaration_ within
the _CtrlConfigurationType_ declaration is: _CtrlConfigurationType_ParameterSet_ .

The _NamespaceUri_ for all _NodeIds_ [defined here is http://PLCopen.org/OpcUa/IEC61131-3/](http://plcopen.org/OpcUa/IEC61131-3/)

A computer processible version of the complete Information Model defined in this specification is also
provided. It follows the XML Information Model schema syntax defined in OPC 10000-6.

The Information Model Schema released with this version of the specification can be found here:

[http://www.opcfoundation.org/UA/schemas/PLCOpen/1.02/Opc.Ua.PLCopen.NodeSet2_V1.02.xml](http://www.opcfoundation.org/UA/schemas/PLCOpen/1.02/Opc.Ua.PLCopen.NodeSet2_V1.02.xml)

**A.2** **Profile URIs for IEC 61131-3 Information Model**

Table 43 defines the Profile URIs for the IEC 61131-3 Information Model companion specification.

||Table 43 – Profile URIs|
|---|---|
|**Profile**|**Profile URI**|
|Controller Operation Server Facet|http://PLCopen.org/OpcUa/IEC61131-3/Profile/Server/ControllerOperation|
|Controller Engineering Server Facet|http://PLCopen.org/OpcUa/IEC61131-3/Profile/Server/ControllerEngineering|
|Controller Engineering Client Facet|http://PLCopen.org/OpcUa/IEC61131-3/Profile/Client/ControllerEngineering|

**A.3** **Namespace for IEC61131-3 Function Blocks**

The namespace for all _Ctrl Function Block Type_ nodes defined in other PLCopen documents like
_Motion_ _Ctrl Function Blocks_ is “http://PLCopen.org/OpcUa/IEC61131-3/FB/”.

The CSV file containing the numeric identifiers for this namespace can be found here:

[http://www.PLCopen.org/OpcUa/IEC61131-3/FB/NodeIds.csv](http://www.plcopen.org/OpcUa/IEC61131-3/FB/NodeIds.csv)

The _NodeIds_ for the defined nodes are composed of this namespace and the numeric identifier for the
defined node.

<!-- page: 64 -->
OPC 30000: 61131-3 Model for PLCs 60 V 1.02

**Annex B (informative): PLCopen XML Additional Data Schema**

**B.1** **XML Schema**

```
<?xml version="1.0" encoding="UTF-8"?>
<xsd:schema xmlns:pra="http://www.plcopen.org/xml/tc6_0200/OpcUa"
       xmlns:xsd="http://www.w3.org/2001/XMLSchema"
       targetNamespace="http://www.plcopen.org/xml/tc6_0200/OpcUa">

<xsd:simpleType name="AccessLevel">
<xsd:restriction base="xsd:string">
<xsd:enumeration value="Read" />
<xsd:enumeration value="Write" />
<xsd:enumeration value="ReadWrite" />
</xsd:restriction>
</xsd:simpleType>

<xsd:simpleType name="Visible">
<xsd:restriction base="xsd:string">
<xsd:enumeration value="Yes" />
<xsd:enumeration value="No" />
</xsd:restriction>
</xsd:simpleType>

<xsd:complexType name="InstrumentRange">
<xsd:attribute name="Low" type="xsd:double" use="required" />
<xsd:attribute name="High" type="xsd:double" use="required" />
</xsd:complexType>

<xsd:complexType name="EuRange">
<xsd:attribute name="Low" type="xsd:double" use="required" />
<xsd:attribute name="High" type="xsd:double" use="required" />
</xsd:complexType>

<xsd:complexType name="EUInformation">
<xsd:sequence>
<xsd:element name="DisplayName" type="LocalizedText" minOccurs="1" maxOccurs="1"/>
<xsd:element name="Description" type="LocalizedText" minOccurs="0" maxOccurs="1"/>
</xsd:sequence>
<xsd:attribute name="NamespaceUri" type="xsd:string" use="optional" />
<xsd:attribute name="UnitId" type="xsd:int" use="optional" />
</xsd:complexType>

<xsd:complexType name="InstanceInformation">
<xsd:sequence>
<xsd:element name="NodeId" type="xsd:string" minOccurs="1" maxOccurs="1"/>
<xsd:element name="InstanceNamespaceUri" type="xsd:string" minOccurs="1" maxOccurs="1"/>
<xsd:element name="Delimiter" type="xsd:string" minOccurs="0" maxOccurs="1"/>
</xsd:sequence>
</xsd:complexType>

<xsd:complexType name="LocalizedText">
<xsd:simpleContent>
<xsd:extension base="xsd:string">
<xsd:attribute name="Key" type="xsd:string" use="optional" default="" />
</xsd:extension>
</xsd:simpleContent>
</xsd:complexType>

<xsd:complexType name="NodeId">
<xsd:sequence>
<xsd:element name="Identifier" type="xsd:string" minOccurs="0"
maxOccurs="1" nillable="true" />
</xsd:sequence>
</xsd:complexType>

</xsd:schema>

```
