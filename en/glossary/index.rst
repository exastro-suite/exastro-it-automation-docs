==========
Glossary
==========
.. glossary::

    Ansible Execution Agent
        An agent function for executing the work of "Ansible-Legacy", "Ansible-Pioneer", and "Ansible-LegacyRole" in ITA using the PULL method.

    Ansible-Legacy
        The most basic Ansible usage mode, in which Playbooks are registered as a "collection of materials" and multiple Playbooks are combined and executed as a single unit of work (Movement).

    Ansible-LegacyRole
        An ITA-specific execution mode that uses the powerful Ansible feature "Role" to achieve more systematic and reusable automation.

    Ansible-Pioneer
        An execution mode that automates work involving interactive exchanges of information.

    Ansible Common Interface Information
        A function for selecting which execution engine ("Ansible Core", "Ansible Automation Controller", or "Ansible Execution Agent") ITA uses, and for maintaining (viewing/updating) the connection interface information for the execution engine server.

    Backyard
        Refers to the mechanism of function-level processing that runs in the background.

    CI/CD for IaC
        A mechanism for automating continuous integration/continuous delivery (CI/CD) of IaC (Infrastructure as Code) by linking with a Git repository.

    CMDB (Configuration Management Database)
        A database for centrally managing information about all the elements (configuration items) that make up an IT system and the relationships between them.

    Conductor
        A function for automating complex work flows by combining multiple automation tasks in ITA, such as workflows and job flows.

    Conductor Class
        A blueprint (template) for Conductor's automation flow. It defines and manages the flow from the start to the end of work, and the processing of each step (node).

    Conductor Node
        Individual steps (components) that make up a Conductor class. There are various types including start nodes, end nodes, execution nodes (Movement), and branch nodes.

    Conductor Instance
        An execution entity generated when executing a Conductor class. It operates based on the Conductor class blueprint and holds execution status and results.

    Conductor Work History
        A function that manages the execution history of Conductor classes. It records the start time, end time, execution status, execution results, and error information for each execution instance.

    Conductor Node Instance
        The execution entity of individual steps (nodes) generated when executing a Conductor class. It performs node status management, maintains execution results, and passes control flow to the next node during work execution.

    Exastro Administration Service URL
        A dedicated URL for accessing the system administrator functions of ITA.

    IaC Variable
        A mechanism for managing values that can be changed dynamically within IaC (Infrastructure as Code) code.

    kym File
        A dedicated archive file used to migrate workspace-level configuration information of ITA between environments.

    Movement
        This describes the smallest unit of work in ITA. A single Movement execution is the same as a single run of an Ansible Playbook.

    OASE
        A function that analyzes event information obtained from external sources and supports the automation of responses to those events.

    OASE TTL (Time To Live)
        The period (in seconds) during which an event obtained by an agent is treated as a target of rule evaluation.

    OASE Action
        The response to a failure that OASE executes when the conditions set in a rule are met.

    OASE Event
        Information about system status changes or failures that OASE receives from external systems such as monitoring systems.

    OASE Conclusion Event
        An event generated in OASE to represent a specific situation or state.

    OASE Evaluation
        The entire process in which OASE filters received events and checks them against rules.

    OASE Filter
        A mechanism for OASE to select and narrow down received events based on specific conditions before processing them.

    OASE Label
        Metadata (additional information) that OASE uses to classify and identify received events.

    OASE Rule
        The decision criteria of OASE that link "events" and "actions".

    Playbook
        A file that describes the work procedure to be automated.

    Playbook Material
        Individual Playbook files and related files registered in ITA for the purpose of reuse.

    Terraform-CLI
        A function that enables ITA to link with "Terraform" installed in the same environment and to manage infrastructure more efficiently and safely.

    Terraform-Cloud/EP
        A function that enables ITA to link with the external services "Terraform Cloud" and "Terraform Enterprise" and to manage infrastructure more efficiently and safely.

    Install Driver (Exastro IT Automation Option Settings)
        A setting item for specifying which automation drivers are linked to a new organization when it is created.

    Organization
        The unit of a tenant in the multi-tenant function. It is a completely private space in which data is never shared, even within the same Exastro system.

    Orchestrator
        A function that integrates multiple small automation tasks and manages them as one large automation process.

    Optional Parameter
        An argument that is not required (can be omitted) when executing a function, command, program, etc.

    Operation
        The operation is associated with a target and parameters for the task to be performed.

    Environment
        Refers to the entire execution infrastructure required to use ITA, including servers, networks, and software.

    Environment Migration Mode (Export)
        A mode that exports all the data of specific menus (functions) registered in ITA together as a file.

    Common Variable Usage List
        A function for centrally managing information on variables shared by multiple automation processes, and for visualizing and understanding which process refers to which variable.

    Target Server
        The server on which Exastro IT Automation performs operations using Ansible.

    Time-specified Mode (Export)
        A mode that exports only the data updated after a specified time, as a differential export.

    Collection Function
        A function that automatically registers values in a parameter sheet based on the work execution results (source files output in a specified format) of ITA.

    Substitution Value Management
        A function for dynamically assigning values when automation processing is executed and for managing them centrally.

    Substitution Value Auto-registration
        A mechanism for automatically assigning values entered in a parameter sheet to variables used in automation processing (such as Playbooks).

    Dialog File
        A file that describes the work procedure and responses for automating interactive work (Interactive Session).

    Multi-level Variable Array Combination Management
        A mechanism for combining multiple multi-level variables (nested lists or dictionaries) and dynamically generating the necessary combinations of variables according to the execution environment or scenario.

    Multi-level Variable Member Management
        A function for managing complex data structures with multiple levels (nested lists or dictionaries) on the ITA GUI.

    Vertical Menu
        An ITA-specific input form for repeatedly entering a data set consisting of multiple items on the GUI.

    Data Sheet
        A data structure for managing fixed-value parameters used by ITA.

    Template Embedded Variable
        A mechanism for dynamically embedding the values of variables managed in Ansible into placeholders in a template file.

    Driver
        A software module for linking with external IT automation tools and cloud services.

    Parameter Sheet
        A data structure for managing system parameter information.

    Bundle
        A function for packaging automation assets.

    Comparison Function
        A function that compares parameter sheets created with the ITA parameter sheet creation function and outputs the differences.

    Link Target Menu
        A menu that can be linked (associated) with other menus.

    File Embedded Variable
        A mechanism for defining variables commonly used by multiple automation processes in a single file and embedding that file into a Playbook.

    ITA-specific Variable
        Special variables that are defined in advance so that information managed inside the system can be referenced from Ansible playbooks.

    Global Variable
        A variable that can be used across multiple playbooks and workspaces.

    Global Variable (Sensitive)
        A variable that can be used across multiple playbooks and workspaces and that contains highly confidential information.

    Multi-level Variable
        A variable with a hierarchical (nested) data structure.

    Normal Variable
        Among the variables used in Ansible playbooks, a variable that holds a single value.

    Template Embedding Variable
        A variable used to dynamically replace specific strings in a template file at execution time.

    File Embedding Variable
        A function used to manage a file itself as a variable and to copy the entire file to a specific location at execution time.

    Multiple Specific Value Variable
        A concept for managing list-type variables used in Ansible playbooks on the GUI.

    Member Variable
        An item for managing variables used in Ansible playbooks on the ITA GUI.

    Unmanaged Variable
        A reserved variable of Ansible.

    Unmanaged Variable List
        A list showing Ansible reserved variables and which automation processes use them.

    Variable Nesting
        Refers to the function for handling variables with nested data structures.

    Host Group
        A group that organizes a set of hosts into logical units (functions or roles).

    Host Variable File (Host Variable Definition File)
        A file generated by ITA for setting variables that differ for each host when a playbook is executed.

    Menu Group
        A function for organizing the many menus of ITA into logical groups to improve operational efficiency and security.

    User
        Refers to all users of ITA. The user types are general user, organization administrator, and system administrator.

    User Type: Organization Administrator
        A user with independent administrative authority within a specific organization.

    User Type: System Administrator
        A user with the highest authority who manages the entire ITA system.

    User Type: User
        A user who uses ITA on a daily basis to execute automated tasks (playbooks) and manage resources.

    Service Account User
        A user account used to link with external systems and services.

    Label
        A label consists of a "key" and a "value" and represents an attribute of the event to which it is assigned.
        Events are recognized by the assigned "key" and "value".

    Resource Plan
        A setting for managing the amount of resources available to each organization.

    Role
        A set of permissions for operations (create, update, delete) on users and resources within a workspace.

    Role Package File
        A dedicated file format used by the Ansible-LegacyRole driver for registering Ansible roles in ITA.

    Workspace
        A work area for centralizing system configuration information and design information for automation tasks.
