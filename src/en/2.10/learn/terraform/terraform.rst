==================
Provisioning IaaS
==================

| In this scenario, as a simple example, you will learn the basic operations of Exastro IT Automation using IaaS provisioning as the subject.


Creating the Work Overview
==========================

| Before thinking about specific parameter settings or work procedures, start by making a work plan.
| First, let's briefly organize information such as when, on which device, what, and how.

.. list-table:: Work policy
   :widths: 10 15
   :header-rows: 0

   * - Work execution date and time
     - 2024/04/01 12:00:00
   * - Work target
     - server01(RHEL8)
   * - Work content
     - IaaS provisioning

Registering the Work Overview
-----------------------------

| In operation registration, you define the work overview used when performing the work.
| Fill in the operation information based on the work policy decided earlier.

| From :menuselection:`Basic Console --> Operation List`, register the work execution date and time and the work name.

.. figure:: /images/learn/quickstart/Terraform_scenario1/オペレーション登録.png
   :width: 1200px
   :alt: Operation registration

.. list-table:: Operation registration content
   :widths: 10 15
   :header-rows: 1

   * - Operation name
     - Scheduled date for execution
   * - :kbd:`TF-AzureVM Build`
     - :kbd:`2024/04/01 12:00:00`

.. tip::
   | In this scenario, any date and time is fine for the work execution date and time, but if the work date is fixed, we recommend setting the exact scheduled date and time of the work.
   | For work that is performed repeatedly, such as periodic work, where the work date is not fixed, there is no problem registering the current date and time.

Workspace list
====================

| In Workspace list, you maintain (view/register/update/delete discarded resources) the Workspaces used by Terraform.

| Create a Workspace in order to execute Terraform commands.
| From :menuselection:`Terraform CLI --> Workspace list`, create a Workspace named "tfe_ws001" for executing Terraform commands.

.. figure:: /images/learn/quickstart/Terraform_scenario1/Workspace作成.png
   :width: 1200px
   :alt: Workspace creation

.. list-table:: Setting values for Movement information
   :widths: 20 10
   :header-rows: 1

   * - Workspace name
     - Remarks
   * - :kbd:`tfe_ws001`
     -

Setting Work Items
------------------

| In Exastro IT Automation, work is managed in units called Movements, which correspond to work items in a work procedure document.
| Because a Movement must be linked to a Workspace as Terraform Dedicated information, the target must be registered in advance in "Workspace list".

| From :menuselection:`Terraform CLI --> Movement List`, register a Movement for IaaS provisioning.

.. figure:: /images/learn/quickstart/Terraform_scenario1/Movement登録.png
   :width: 1200px
   :alt: Movement registration

.. list-table:: Setting values for Movement information
   :widths: 10 10
   :header-rows: 2

   * - Movement name
     - Terraform Dedicated information
   * -
     - Workspace
   * - :kbd:`tfe_mov001`
     - :kbd:`tfe_ws001`

Module Materials
----------------

| In Module Materials, you maintain (view/register/update/discard) the Modules created by users.

| Register the Module files to be used from Module Materials.
| The Module files to be used are as follows.
| In this scenario, main.tf and variables.tf are used.

.. code-block:: hcl
   :caption: main.tf

   provider "azurerm" {
     features {}
     subscription_id = var.subscription_id
     client_id       = var.client_id
     client_secret   = var.client_secret
     tenant_id       = var.tenant_id
   }

   resource "azurerm_resource_group" "hogehoge" {
     name = var.resource_group_name
     location = var.location
   }

   resource "azurerm_resource_group" "hogehoge" {
     name = "terraform-ita-test99"
     location = var.location
   }

   /*
   resource "azurerm_network_security_group" "hogehoge" {
       name =var.security_group
       location = azurerm_resource_group.hogehoge.location
       resource_group_name = azurerm_resource_group.hogehoge.name

       security_rule {
           name                       = "SSH"
           priority                   = 1001
           direction                  = "Inbound"
           access                     = "Allow"
           protocol                   = "Tcp"
           source_port_range          = "*"
           destination_port_range     = "22"
           source_address_prefix      = "*"
           destination_address_prefix = "*"
       }
       security_rule {
           name                       = "HTTP"
           priority                   = 1002
           direction                  = "Inbound"
           access                     = "Allow"
           protocol                   = "Tcp"
           source_port_range          = "*"
           destination_port_range     = "80"
           source_address_prefix      = "*"
           destination_address_prefix = "*"
       }
   }

   resource "azurerm_virtual_network" "hogehoge" {
     name = var.Vnet_name
     address_space = [var.Vnet_address_space]
     location = azurerm_resource_group.hogehoge.location
     resource_group_name = azurerm_resource_group.hogehoge.name
   }

   resource "azurerm_subnet" "hogehoge" {
       name                 = var.subnet_name
       resource_group_name  = azurerm_resource_group.hogehoge.name
       virtual_network_name = azurerm_virtual_network.hogehoge.name
       address_prefixes     = [var.address_prefixes]
   }

   resource "azurerm_public_ip" "hogehoge" {
     count                 = var.VM_count
     name                  = "${var.public_ip_name}-${count.index}"
     location              = azurerm_resource_group.hogehoge.location
     resource_group_name   = azurerm_resource_group.hogehoge.name
     allocation_method     = var.allocation_method
     domain_name_label     = "${var.domain_name_label}-${count.index}"
   }

   resource "azurerm_network_interface" "hogehoge" {
       count               = var.VM_count
       name                = "${var.network_interface_name}-${count.index}"
       location            = azurerm_resource_group.hogehoge.location
       resource_group_name = azurerm_resource_group.hogehoge.name

       ip_configuration {
           name                          = var.NIC_name
           subnet_id                     = azurerm_subnet.hogehoge.id
           private_ip_address_allocation = var.allocation_method
           public_ip_address_id          = azurerm_public_ip.hogehoge[count.index].id
       }
   }

   resource "azurerm_network_interface_security_group_association" "hogehoge" {
     count = var.VM_count
     network_interface_id      = azurerm_network_interface.hogehoge[count.index].id
     network_security_group_id = azurerm_network_security_group.hogehoge.id
   }

   resource "azurerm_linux_virtual_machine" "hogehoge" {
     count                 = var.VM_count
     name                  = "${var.VM_name}-${count.index}"
     resource_group_name   = azurerm_resource_group.hogehoge.name
     location              = azurerm_resource_group.hogehoge.location
     size                  = var.VM_size
     admin_username        = var.admin_username
     network_interface_ids = [azurerm_network_interface.hogehoge[count.index].id]

     admin_ssh_key {
     username   = var.admin_username
     public_key = var.ssh_public_key
     }

     os_disk {
       name                 = "${var.os_disk_name}-${count.index}"
       caching              = var.caching
       storage_account_type = var.storage_account_type
     }

     source_image_reference {
       publisher = var.publisher
       offer     = var.offer
       sku       = var.sku
       version   = var.source_image_version
     }
   }
   */

.. code-block:: bash
   :caption: variables.tf

   variable "subscription_id" {}
   variable "tenant_id" {}
   variable "client_id" {}
   variable "client_secret" {}
   variable "resource_group_name" {}
   variable "location" {}
   /*
   variable "security_group" {}
   variable "Vnet_name" {}
   variable "Vnet_address_space" {}
   variable "subnet_name" {}
   variable "address_prefixes" {}
   variable "public_ip_name" {}
   variable "allocation_method" {}
   variable "domain_name_label" {}
   variable "network_interface_name" {}
   variable "NIC_name" {}
   variable "VM_name" {}
   variable "VM_size" {}
   variable "publisher" {}
   variable "offer" {}
   variable "sku" {}
   variable "source_image_version" {}
   variable "admin_username" {}
   variable "ssh_public_key" {}
   variable "os_disk_name" {}
   variable "caching" {}
   variable "storage_account_type" {}
   variable "VM_count" {}
   */

| From :menuselection:`Terraform CLI --> Module Materials`, register the Module materials for IaaS provisioning.

.. figure:: /images/learn/quickstart/Terraform_scenario1/Module素材集.png
   :width: 1200px
   :alt: Module materials

.. list-table:: Setting values for Module materials information
   :widths: 10 10
   :header-rows: 1

   * - Module material name
     - Module material
   * - :kbd:`variables`
     - :kbd:`variables.tf`
   * - :kbd:`main`
     - :kbd:`main.tf`

Movement-Module Link
--------------------

| From :menuselection:`Terraform CLI --> Movement-Module Link`, link the Movement and the Module materials.

.. figure:: /images/learn/quickstart/Terraform_scenario1/Movement-Module紐付.png
   :width: 1200px
   :alt: Movement-Module link

.. list-table:: Registering Movement-Module link information
  :widths: 10 10
  :header-rows: 1

  * - Movement name
    - Module material
  * - :kbd:`tfe_mov001`
    - :kbd:`main`
  * - :kbd:`tfe_mov001`
    - :kbd:`variables`

Creating the Parameter Sheet
----------------------------

| In :menuselection:`Parameter sheet create`, you manage the parameter sheets for registering the setting values (parameters) used during the work.

| Create a parameter sheet for the Azure credentials.
| From :menuselection:`Parameter sheet create --> Parameter sheet definition and creation`, create a parameter sheet named "Azure Parameters" to manage the Azure credentials.

.. figure:: /images/learn/quickstart/Terraform_scenario1/パラメータシート作成①.png
   :width: 1200px
   :alt: Parameter sheet create

.. list-table:: Setting values for the items of the parameter sheet creation (Azure Parameters)
   :widths: 10 10 10 10 10 10 10
   :header-rows: 2

   * - Group
     - Azure Credentials
     - Azure Credentials
     - Azure Credentials
     - Azure Credentials
     - Target
     - Target
   * - Setting item
     - Item 1 setting value
     - Item 2 setting value
     - Item 3 setting value
     - Item 4 setting value
     - Item 5 setting value
     - Item 6 setting value
   * - Item name
     - :kbd:`Subscription ID`
     - :kbd:`Tenant ID`
     - :kbd:`Client ID`
     - :kbd:`Client Secret`
     - :kbd:`Resource Group Name`
     - :kbd:`Location`
   * - Item name (for REST API)
     - :kbd:`subscription_id`
     - :kbd:`tenant_id`
     - :kbd:`client_id`
     - :kbd:`client_secret`
     - :kbd:`resource_group_name`
     - :kbd:`location`
   * - Input method
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
     - :kbd:`Password`
     - :kbd:`String (single line)`
     - :kbd:`String (single line)`
   * - Maximum bytes
     - :kbd:`128`
     - :kbd:`128`
     - :kbd:`128`
     - :kbd:`128`
     - :kbd:`128`
     - :kbd:`128`
   * - Regular expression
     -
     -
     -
     -
     -
     -
   * - Default value
     -
     -
     -
     -
     -
     -
   * - Required
     - ✓
     - ✓
     - ✓
     - ✓
     - ✓
     - ✓
   * - Uniqued
     -
     -
     -
     -
     -
     -
   * - Description
     -
     -
     -
     -
     -
     -
   * - Remarks
     -
     -
     -
     -
     -
     -

.. list-table:: Setting values for the parameter sheet creation information of the parameter sheet creation (Azure Parameters)
   :widths: 5 10
   :header-rows: 1

   * - Setting item
     - Setting value
   * - Item No.
     - (Auto-filled)
   * - Menu name
     - :kbd:`Azure Parameters`
   * - Menu name (REST)
     - :kbd:`azure_parameters`
   * - Creation target
     - :kbd:`Parameter Sheet(Operation)`
   * - Display order
     - :kbd:`1`
   * - Use bundle
     - Do not check "Use" (disabled)
   * - Last update date/time
     - (Auto-filled)
   * - Last updated by
     - (Auto-filled)

Linking Parameter Sheet Items and Module File Variables
-------------------------------------------------------

| From :menuselection:`Terraform CLI --> Substitution value auto-registration setting`, configure the substitution of the parameters entered in the Azure Parameters items.

.. figure:: /images/learn/quickstart/Terraform_scenario1/代入値自動登録.png
   :width: 1200px
   :alt: Substitution value auto-registration setting

.. list-table:: Setting values for the auto-assignment registration settings
  :widths: 45 10 10 20 10
  :header-rows: 2

  * - Parameter sheet(From)
    - Registration method
    - Movement name
    - IaC variable(To)
    -
  * - Menu group:Menu:Item
    -
    -
    - Movement name:Variable name
    - HCL setting
  * - :kbd:`Substitution value:Azure Parameters/Target/Resource Group Name`
    - :kbd:`Value Type`
    - :kbd:`tfe_mov001`
    - :kbd:`tfe_mov001:resource_group_name`
    - :kbd:`False`

  * - :kbd:`Substitution value:Azure Parameters/Target/Location`
    - :kbd:`Value Type`
    - :kbd:`tfe_mov001`
    - :kbd:`tfe_mov001:location`
    - :kbd:`False`

  * - :kbd:`Substitution value:Azure Parameters/Credentials/Client ID`
    - :kbd:`Value Type`
    - :kbd:`tfe_mov001`
    - :kbd:`tfe_mov001:client_id`
    - :kbd:`False`

  * - :kbd:`Substitution value:Azure Parameters/Credentials/Client Secret`
    - :kbd:`Value Type`
    - :kbd:`tfe_mov001`
    - :kbd:`tfe_mov001:client_secret`
    - :kbd:`False`

  * - :kbd:`Substitution value:Azure Parameters/Credentials/Subscription ID`
    - :kbd:`Value Type`
    - :kbd:`tfe_mov001`
    - :kbd:`tfe_mov001:subscription_id`
    - :kbd:`False`

  * - :kbd:`Substitution value:Azure Parameters/Credentials/Tenant ID`
    - :kbd:`Value Type`
    - :kbd:`tfe_mov001`
    - :kbd:`tfe_mov001:tenant_id`
    - :kbd:`False`

Executing the Work
==================

| In the parameter sheet, you register the parameters of the values you want to set for each device.
| In this scenario, you register the values of "Subscription ID", "Tenant ID", "Client ID", and "Client Secret" as the Azure credentials, and "Resource Group Name" and "Location" as the target.

Setting Parameters
------------------

| From :menuselection:`Input --> Azure Parameters`, register the parameters for the host.

.. figure:: /images/learn/quickstart/Terraform_scenario1/パラメータ登録①.png
   :width: 1200px
   :alt: Parameter registration

.. list-table:: Setting values for server basic information parameters
  :widths: 10 15 10 10 15 15 10
  :header-rows: 3

  * - Operation
    - Parameter
    -
    -
    -
    -
    -
  * -
    - Azure Credentials
    - Azure Credentials
    - Azure Credentials
    - Azure Credentials
    - Target
    - Target
  * - Operation name
    - Subscription ID
    - Tenant ID
    - Client ID
    - Client Secret
    - Resource Group Name
    - Location
  * - TF-AzureVM Build
    - (Any subscription ID)
    - (Any tenant ID)
    - (Any client ID)
    - (Any client secret)
    - (Any resource group name)
    - (Any location)

Executing the Work
------------------

#. Execute the work

   | From :menuselection:`Terraform --> Task Execution`, select the :kbd:`tfe_mov001` Movement and press :guilabel:` Task Execution`.
   | Next, in :menuselection:`Task Execution Settings`, select :kbd:`TF-AzureVM Build` as the operation and press :guilabel:`Confirm Selection`.

   | The :menuselection:`Check operation status` screen opens. After the execution is completed, confirm that the status is "Completed".

.. figure:: /images/learn/quickstart/Terraform_scenario1/作業実行.png
   :width: 1200px
   :alt: Work execution

#. Post-execution work

   | From :menuselection:`Terraform CLI--> Workspace`, select the :kbd:`tfe_ws001` Workspace and press :kbd:`Delete Resources`.

Summary
=======

| In this scenario, we introduced the basic operations and concepts of Exastro IT Automation through an IaaS provisioning scenario.
| If you would like more detailed information, see :doc:`../../../manuals/index`.
