# Wireless Network Security

<!-- PDF_PAGE: 1225 -->

# PDF p. 1225

Chapter Chapter 24


                           eless
                 Wireless Network Security

              Network Security
24.1 Wireless Security

      Wireless Network Threats
      Wireless Security Measures
24.2 Mobile Device Security

      Security Threats
      Mobile Device Security Strategy
24.3 IEEE 802.11 Wireless LAN Overview

      The Wi-Fi Alliance
      IEEE 802 Protocol Architecture
      IEEE 802.11 Network Components and Architectural
      Model
      IEEE 802.11 Services
24.4 IEEE 802.11i Wireless LAN Security

      IEEE 802.11i Services
      IEEE 802.11i Phases of Operation
      Discovery Phase
      Authentication Phase
      Key Management Phase
      Protected Data Transfer Phase
      The IEEE 802.11i Pseudorandom Function
24.5 Key Terms, Review Questions, and Problems




                   Page 1225 of 1641

[Original PDF p. 1225 — check-p1225 no Drive](https://drive.google.com/file/d/1-DGTXDmuT5ktjza84MJFCVPW4orTh9yI/view?usp=drivesdk) `Imagens/computer-security/check-p1225.png`

<!-- PDF_PAGE: 1226 -->

# PDF p. 1226

## Learning Objectives

## After studying this chapter, you should be able to:

- Present an overview of security threats and countermeasures for wireless networks.
- Understand the unique security threats posed by the use of mobile devices with enterprise networks.
- Describe the principal elements in a mobile device security strategy.
- Understand the essential elements of the IEEE 802.11 wireless LAN standard.
- Summarize the various components of the IEEE 802.11i wireless LAN security architecture.

Wireless networks and communication links have become pervasive for both personal and organizational communications. A wide variety of technologies and network types have been adopted, including Wi-Fi, Bluetooth, WiMAX, ZigBee, and mobile phone technologies. Although the security threats and countermeasures discussed throughout this text apply to wireless networks and communications links, there are some unique aspects to the wireless environment.

This chapter begins with a general overview of wireless security issues. We then focus on the relatively new area of mobile device security, examining threats and countermeasures for mobile devices used in the enterprise. Then, we look at the IEEE 802.11i standard for wireless LAN security. This standard is part of IEEE 802.11, also referred to as Wi-Fi. We begin the discussion with an overview of IEEE 802.11, then we look in some detail at IEEE 802.11i.

<!-- PDF_PAGE: 1227 -->

# PDF p. 1227

## 24.1 Wireless Security

Wireless networks and the wireless devices that use them introduce a host of security problems over and above those found in wired networks. Some of the key factors contributing to the higher security risk of wireless networks compared to wired networks include the following [MA10]:

- Channel: Wireless networking typically involves broadcast communications, which is far more susceptible to eavesdropping and jamming than wired networks. Wireless networks are also more vulnerable to active attacks that exploit vulnerabilities in communications protocols.
- Mobility: Wireless devices are, in principal and usually in practice, far more portable and mobile than wired devices. This mobility results in a number of risks, which are described subsequently.
- Resources: Some wireless devices, such as smartphones and tablets, have sophisticated operating systems but limited memory and processing resources with which to counter threats, including denial of service and malware.
- Accessibility: Some wireless devices, such as sensors and robots, may be left unattended in remote and/or hostile locations. This greatly increases their vulnerability to physical attacks.

In simple terms, the wireless environment consists of three components that provide point of attack (see Figure 24.1). The wireless client can be a mobile phone, a Wi-Fi enabled laptop or tablet, a wireless sensor, a Bluetooth device, and so on. The wireless access point provides a connection to the network or service. Examples of access points are mobile phone towers, Wi-Fi hot spots, and wireless access points to wired local or wide-area networks. The transmission medium, which carries the radio waves for data transfer, is also a source of vulnerability.

<!-- PDF_PAGE: 1228 -->

# PDF p. 1228

Figure 24.1 Wireless Networking Components



In a wireless network, the access point broadcasts signals to the end point, such as a laptop.

### Visual source notes

The wireless model illustrates communication between an endpoint and an access point.

[Original PDF p. 1228 — asset-p1228-01 no Drive](https://drive.google.com/file/d/1evaDH9Mqe-bG2Z_z6MYad5HHdoeVTngd/view?usp=drivesdk) `Imagens/computer-security/asset-p1228-01.png` · [Original PDF p. 1228 — check-p1228 no Drive](https://drive.google.com/file/d/1IpSn2bzxQUBaJXsgarigq7JfLqsEJUJW/view?usp=drivesdk) `Imagens/computer-security/check-p1228.png`

<!-- PDF_PAGE: 1229 -->

# PDF p. 1229

## Wireless Network Threats

[CHOI08] lists the following security threats to wireless networks:

- Accidental association: Company wireless LANs or wireless access points to wired LANs in close proximity (e.g., in the same or neighboring buildings) may create overlapping transmission ranges. A user intending to connect to one LAN may unintentionally lock on to a wireless access point from a neighboring network. Although the security breach is accidental, it nevertheless exposes resources of one LAN to the accidental user.
- Malicious association: In this situation, a wireless device is configured to appear to be a legitimate access point, enabling the operator to steal passwords from legitimate users then penetrate a wired network through a legitimate wireless access point.
- Ad hoc networks: These are peer-to-peer networks between wireless computers with no access point between them. Such networks can pose a security threat due to a lack of a central point of control.
- Nontraditional networks: Nontraditional networks and links, such as personal network Bluetooth devices, barcode readers, and handheld PDAs pose a security risk both in terms of eavesdropping and spoofing.
- Identity theft (MAC spoofing): This occurs when an attacker is able to eavesdrop on network traffic and identify the MAC address of a computer with network privileges.
- Man-in-the middle attacks: This type of attack was described in Chapter 21 in the context of the Diffie-Hellman key exchange protocol. In a broader sense, this attack involves persuading a user and an access point to believe that they are talking to each other when in fact the communication is going through an intermediate attacking device. Wireless networks are particularly vulnerable to such attacks.

<!-- PDF_PAGE: 1230 -->

# PDF p. 1230

- Denial of service (DoS): This type of attack was discussed in detail in Chapter 7. In the context of a wireless network, a DoS attack occurs when an attacker continually bombards a wireless access point or some other accessible wireless port with various protocol messages designed to consume system resources. The wireless environment lends itself to this type of attack because it is so easy for the attacker to direct multiple wireless messages at the target.
- Network injection: A network injection attack targets wireless access points that are exposed to nonfiltered network traffic, such as routing protocol messages or network management messages. An example of such an attack is one in which bogus reconfiguration commands are used to affect routers and switches to degrade network performance.

<!-- PDF_PAGE: 1231 -->

# PDF p. 1231

## Wireless Security Measures

Following [CHOI08], we can group wireless security measures into those dealing with wireless transmissions, wireless access points, and wireless networks (consisting of wireless routers and endpoints).

## Securing Wireless Transmissions

The principal threats to wireless transmission are eavesdropping, altering or inserting messages, and disruption. To deal with eavesdropping, two types of countermeasures are appropriate:

- Signal-hiding techniques: Organizations can take a number of measures to make it more difficult for an attacker to locate their wireless access points, including turning off service set identifier (SSID) broadcasting by wireless access points, assigning cryptic names to SSIDs, reducing signal strength to the lowest level that still provides requisite coverage, and locating wireless access points in the interior of the building away from windows and exterior walls. Greater security can be achieved by the use of directional antennas and of signal-shielding techniques.
- Encryption: Encryption of all wireless transmission is effective against eavesdropping to the extent that the encryption keys are secured.

The use of encryption and authentication protocols is the standard method of countering attempts to alter or insert transmissions.

The methods discussed in Chapter 7 for dealing with denial of service apply to wireless transmissions. Organizations can also reduce the risk of unintentional DoS attacks. Site surveys can detect the existence of other devices using the same frequency range to help determine where to locate wireless access points. Signal strengths can be adjusted and shielding used in an attempt to isolate a wireless environment from competing nearby transmissions.

<!-- PDF_PAGE: 1232 -->

# PDF p. 1232

## Securing Wireless Access Points

The main threat involving wireless access points is unauthorized access to the network. The principal approach for preventing such access is the IEEE 802.1X standard for port-based network access control. The standard provides an authentication mechanism for devices wishing to attach to a LAN or wireless network. The use of 802.1X can prevent rogue access points and other unauthorized devices from becoming insecure backdoors.

Section 24.3 provides an introduction to 802.1X.

## Securing Wireless Networks

[CHOI08] recommends the following techniques for wireless network security:

1. Use encryption. Wireless routers are typically equipped with built-in encryption mechanisms for router-to-router traffic.
2. Use anti-virus and anti-spyware software and a firewall. These facilities should be enabled on all wireless network endpoints.
3. Turn off identifier broadcasting. Wireless routers are typically configured to broadcast an identifying signal so that any device within range can learn of the router's existence. If a network is configured so authorized devices know the identity of routers, this capability can be disabled to thwart attackers.
4. Change the identifier on your router from the default. Again, this measure thwarts attackers who will attempt to gain access to a wireless network using default router identifiers.
5. Change your router's preset password for administration. This is another prudent step.
6. Allow only specific computers to access your wireless network. A router can be configured to only communicate with approved MAC addresses. Of course, MAC addresses can be spoofed, so this is just one element of a security strategy.

<!-- PDF_PAGE: 1233 -->

# PDF p. 1233

## 24.2 Mobile Device Security

Prior to the widespread use of smartphones, the dominant paradigm for computer and network security in organizations was as follows. Corporate IT was tightly controlled. User devices were typically limited to Windows PCs. Business applications were controlled by IT and either run locally on endpoints or on physical servers in data centers. Network security was based upon clearly defined perimeters that separated trusted internal networks from the untrusted Internet. Today, there have been massive changes in each of these assumptions. An organization's networks must accommodate the following:

- Growing use of new devices: Organizations are experiencing significant growth in employee's use of mobile devices. In many cases, employees are allowed to use a combination of endpoint devices as part of their day-to-day activities.
- Cloud-based applications: Applications no longer run solely on physical servers in corporate data centers. Quite the opposite, applications can run anywhere - on traditional physical servers, on mobile virtual servers, or in the cloud. Additionally, end users can now take advantage of a wide variety of cloud-based applications and IT services for personal and professional use. Facebook can be used for an employee's personal profile or as a component of a corporate marketing campaign. Employees depend upon Skype to speak with friends abroad or for legitimate business video conferencing. Dropbox and Box can be used to distribute documents between corporate and personal devices for mobility and user productivity.
- De-perimeterization: Given new device proliferation, application mobility and cloud-based consumer and corporate services, the notion of a static network perimeter is all but gone. Now, there are a multitude of network perimeters around devices, applications, users, and data. These perimeters have also become quite dynamic

<!-- PDF_PAGE: 1234 -->

# PDF p. 1234

- as they must adapt to various environmental conditions, such as user role, device type, server virtualization mobility, network location, and time of day.
- External business requirements: The enterprise must also provide guests, third-party contractors, and business partners network access using various devices from a multitude of locations.

The central element in all of these changes is the mobile computing device. Mobile devices have become an essential element for organizations as part of the overall network infrastructure. Mobile devices such as smartphones, tablets, and portable USB storage devices provide increased convenience for individuals as well as the potential for increased productivity in the workplace. Because of their widespread use and unique characteristics, security for mobile devices is a pressing and complex issue. In essence, an organization needs to implement a security policy through a combination of security features built into the mobile devices and additional security controls provided by network components that regulate the use of the mobile devices.

<!-- PDF_PAGE: 1235 -->

# PDF p. 1235

## Security Threats

Mobile devices need additional, specialized protection measures beyond those implemented for other client devices, such as desktop and laptop devices that are used only within the organization's facilities and on the organization's networks. NIST SP 800-124 ( Guidelines for Managing the Security of Mobile Devices in the Enterprise , June 2013) lists seven major security concerns for mobile devices. We examine each of these in turn.

## Lack of Physical Security Controls

Mobile devices are typically under the complete control of the user and are used and kept in a variety of locations outside the organization's control, including off premises. Even if a device is required to remain on premises, the user may move the device within the organization between secure and nonsecured locations. Thus, theft and tampering are realistic threats.

The security policy for mobile devices must be based on the assumption that any mobile device may be stolen or at least accessed by a malicious party. The threat is twofold: A malicious party may attempt to recover sensitive data from the device itself or may use the device to gain access to the organization's resources.

## Use of Untrusted Mobile Devices

In addition to company-issued and company-controlled mobile devices, virtually all employees will have personal smartphones and/or tablets. The organization must assume that these devices are not trustworthy. That is, the devices may not employ encryption and either the user or a third party may have installed a bypass to the built-in restrictions on security, operating system use, and so on.

<!-- PDF_PAGE: 1236 -->

# PDF p. 1236

## Use of Untrusted Networks

If a mobile device is used on premises, it can connect to organization resources over the organization's own in-house wireless networks. However, for offpremises use, the user will typically access organizational resources via Wi-Fi or mobile phone access to the Internet and from the Internet to the organization. Thus, traffic that includes an off-premises segment is potentially susceptible to eavesdropping or man-in-the-middle types of attacks. Thus, the security policy must be based on the assumption that the networks between the mobile device and the organization are not trustworthy.

## Use of Untrusted Applications

By design, it is easy to find and install third-party applications on mobile devices. This poses the obvious risk of installing malicious software. An organization has several options for dealing with this threat as described subsequently.

## Interaction with Other Systems

A common feature found on smartphones and tablets is the ability to automatically synchronize data, apps, contacts, photos, and so on with other computing devices and with cloud-based storage. Unless an organization has control of all the devices involved in synchronization, there is considerable risk of the organization's data being stored in an unsecured location plus the risk of the introduction of malware.

## Use of Untrusted Content

Mobile devices may access and use content that other computing devices do not encounter. An example is the Quick Response (QR) code, which is a twodimensional barcode. QR codes are designed to be captured by a mobile device camera and used by the mobile device. The QR code translates to a URL, so a malicious QR code could direct the mobile device to malicious websites.

<!-- PDF_PAGE: 1237 -->

# PDF p. 1237

## Use of Location Services

The GPS capability on mobile devices can be used to maintain a knowledge of the physical location of the device. While this feature might be useful to an organization as part of a presence service, it creates security risks. An attacker can use the location information to determine where the device and user are located, which may be of use to the attacker.

<!-- PDF_PAGE: 1238 -->

# PDF p. 1238

## Mobile Device Security Strategy

With the threats listed in the preceding discussion in mind, we outline the principal elements of a mobile device security strategy. They fall into three categories: device security, client/server traffic security, and barrier security (see Figure 24.2).

Figure 24.2 Mobile Device Security Elements



The four security elements of the mobile device are listed as follows: Firewall, Application or database server, Authentication or access control server, and mobile device configuration server. The firewall limits the scope of data and application access. Authentications and access control protocols are used to verify the device and user and to establish limits on access. Traffic is encrypted, and it uses an S S L or I P sec V P N tunnel. The mobile device is also configured with security mechanisms and parameters to conform to the organization's security policy.

### Visual source notes

The mobile device example shows configuration, VPN traffic, authentication, and firewall-scope controls.

[Original PDF p. 1238 — asset-p1238-01 no Drive](https://drive.google.com/file/d/1Jd6s25TD91X9WFWwMob-lf8rz6IzYRCr/view?usp=drivesdk) `Imagens/computer-security/asset-p1238-01.png` · [Original PDF p. 1238 — check-p1238 no Drive](https://drive.google.com/file/d/1dm9bftVDLE5xaRVFOK0LtuSfDv3tbsFk/view?usp=drivesdk) `Imagens/computer-security/check-p1238.png`

<!-- PDF_PAGE: 1239 -->

# PDF p. 1239

## Device Security

A number of organizations will supply mobile devices for employee use and preconfigure those devices to conform to the enterprise security policy. However, many organizations will find it convenient or even necessary to adopt a bring-your-own-device (BYOD) policy that allows the personal mobile devices of employees to have access to corporate resources. IT managers should be able to inspect each device before allowing network access. IT will want to establish configuration guidelines for operating systems and applications. For example, 'rooted' or 'jail-broken' devices are not permitted on the network, and mobile devices cannot store corporate contacts on local storage. Whether a device is owned by the organization or BYOD, the organization should configure the device with security controls, including the following:

- Enable auto-lock, which causes the device to lock if it has not been used for a given amount of time, requiring the user to re-enter a four-digit PIN or a password to reactivate the device.
- Enable password or PIN protection. The PIN or password is needed to unlock the device. In addition, it can be configured so that e-mail and other data on the device are encrypted using the PIN or password and can only be retrieved with the PIN or password.
- Avoid using auto-complete features that remember user names or passwords.
- Enable remote wipe.
- Ensure that SSL protection is enabled, if available.
- Make sure that software, including operating systems and applications, is up to date.
- Install antivirus software as it becomes available.
- Sensitive data should be prohibited from storage on the mobile device, or it should be encrypted.

<!-- PDF_PAGE: 1240 -->

# PDF p. 1240

- IT staff should also have the ability to remotely access devices, wipe all data of the device, then disable the device in the event of loss or theft.
- The organization may prohibit all installation of third-party applications, implement allowlisting to prohibit installation of all unapproved applications, or implement a secure sandbox that isolates the organization's data and applications from all other data and applications on the mobile device. Any application that is on an approved list should be accompanied by a digital signature and a public-key certificate from an approved authority.
- The organization can implement and enforce restrictions on what devices can synchronize and on the use of cloud-based storage.
- To deal with the threat of untrusted content, security responses can include training of personnel on the risks inherent in untrusted content and disabling camera use on corporate mobile devices.
- To counter the threat of malicious use of location services, the security policy can dictate that such service is disabled on all mobile devices.

## Traffic Security

Traffic security is based on the usual mechanisms for encryption and authentication. All traffic should be encrypted and travel by secure means, such as SSL or IPv6. Virtual private networks (VPNs) can be configured so all traffic between the mobile device and the organization's network is via a VPN.

A strong authentication protocol should be used to limit the access from the device to the resources of the organization. Often, a mobile device has a single device-specific authenticator because it is assumed that the device has only one user. A preferable strategy is to have a two-layer authentication mechanism, which involves authenticating the device and then authenticating the user of the device.

<!-- PDF_PAGE: 1241 -->

# PDF p. 1241

Barrier Security
The organization should have security mechanisms to protect the network
from unauthorized access. The security strategy can also include firewall
policies specific to mobile device traffic. Firewall policies can limit the scope
of data and application access for all mobile devices. Similarly, intrusion
detection and intrusion prevention systems can be configured to have tighter
rules for mobile device traffic.




                                 Page 1241 of 1641

[Original PDF p. 1241 — check-p1241 no Drive](https://drive.google.com/file/d/1TgXN3Y8QfxppFfZF7kzzP6p3cHKncRnZ/view?usp=drivesdk) `Imagens/computer-security/check-p1241.png`

<!-- PDF_PAGE: 1242 -->

# PDF p. 1242

## 24.3 IEEE 802.11 Wireless LAN Overview

IEEE 802 is a committee that has developed standards for a wide range of local area networks (LANs). In 1990, the IEEE 802 Committee formed a new working group, IEEE 802.11 , with a charter to develop a protocol and transmission specifications for wireless LANs (WLANs) . Since that time, the demand for WLANs at different frequencies and data rates has exploded. Keeping pace with this demand, the IEEE 802.11 working group has issued an ever-expanding list of standards. Table 24.1 briefly defines key terms used in the IEEE 802.11 standard.

Table 24.1 IEEE 802.11 Terminology

| Access point (AP)             | Any entity that has station functionality and provides access to the distribution system via the wireless medium for associated stations.                   |
|-------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Basic service set (BSS)       | A set of stations controlled by a single coordination function.                                                                                             |
| Coordination function         | The logical function that determines when a station operating within a BSS is permitted to transmit and may be able to receive PDUs.                        |
| Distribution system (DS)      | A system used to interconnect a set of BSSs and integrated LANs to create an ESS.                                                                           |
| Extended service set (ESS)    | A set of one or more interconnected BSSs and integrated LANs that appear as a single BSS to the LLC layer at any station associated with one of these BSSs. |
| MAC protocol data unit (MPDU) | The unit of data exchanged between two peer MAC entities using the services of the physical layer.                                                          |
| MAC service data unit (MSDU)  | Information that is delivered as a unit between MAC users.                                                                                                  |
| Station                       | Any device that contains an IEEE 802.11 conformant MAC and physical layer.                                                                                  |

[Original PDF p. 1242 — check-p1242 no Drive](https://drive.google.com/file/d/1rflfa9iBFZka-FTGcYCaH0O7f65o7dlm/view?usp=drivesdk) `Imagens/computer-security/check-p1242.png`

<!-- PDF_PAGE: 1243 -->

# PDF p. 1243

## The Wi-Fi Alliance

The first 802.11 standard to gain broad industry acceptance was 802.11b. Although 802.11b products are all based on the same standard, there is always a concern whether products from different vendors will successfully interoperate. To meet this concern, the Wireless Ethernet Compatibility Alliance (WECA), an industry consortium, was formed in 1999. This organization, subsequently renamed the Wi-Fi (Wireless Fidelity) Alliance, created a test suite to certify interoperability for 802.11b products. The term used for certified 802.11b products is Wi-Fi . Wi-Fi certification has been extended to 802.11g products. The Wi-Fi Alliance has also developed a certification process for 802.11a products, called Wi-Fi5 . The Wi-Fi Alliance is concerned with a range of market areas for WLANs, including enterprise, home, and hot spots.

More recently, the Wi-Fi Alliance has developed certification procedures for IEEE 802.11 security standards, referred to as Wi-Fi Protected Access (WPA). The most recent version of WPA, known as WPA3, incorporates all of the features of the IEEE 802.11i WLAN security specification, but with stronger cryptography and other security improvements now required. WPA3 support has been mandatory for certified devices since July 2020.

<!-- PDF_PAGE: 1244 -->

# PDF p. 1244

Scroll right to view entire table

## IEEE 802 Protocol Architecture

Before proceeding, we need to briefly preview the IEEE 802 protocol architecture. IEEE 802.11 standards are defined within the structure of a layered set of protocols. This structure, used for all IEEE 802 standards, is illustrated in Figure 24.3.

Figure 24.3 IEEE 802.11 Protocol Stack



The stack consists of three layers, listed from bottom to top, along with general I E E E 802 and specific I E E E 802.11 functions. Layer 1, Physical. General function: Encoding or decoding of signals, bit transmission or reception, transmission medium. Specific function: Frequency band, definition, wireless signal, encoding. Layer 2, Medium Access Control. General function: Assemble data into the frame, addressing, error detection, and medium access. Specific function: Reliable data delivery, wireless access control, and protocols. Layer 3, logical link control. General function: flow control and error control. Specific function: none.

### Visual source notes

The IEEE layers diagram separates logical link, media access, and physical operations.

[Original PDF p. 1244 — asset-p1244-01 no Drive](https://drive.google.com/file/d/1IsfRrtuGDpXtSOLk-2Z4kQHLr1-nHNqd/view?usp=drivesdk) `Imagens/computer-security/asset-p1244-01.png` · [Original PDF p. 1244 — check-p1244 no Drive](https://drive.google.com/file/d/1PCAfE_vdLZZlaZsB6S2etivW0Z2U25SC/view?usp=drivesdk) `Imagens/computer-security/check-p1244.png`

<!-- PDF_PAGE: 1245 -->

# PDF p. 1245

## Physical Layer

The lowest layer of the IEEE 802 reference model is the physical layer , which includes such functions as encoding/decoding of signals and bit transmission/reception. In addition, the physical layer includes a specification of the transmission medium. In the case of IEEE 802.11, the physical layer also defines frequency bands and antenna characteristics.

## Medium Access Control

All LANs consist of collections of devices that share the network's transmission capacity. Some means of controlling access to the transmission medium is needed to provide an orderly and efficient use of that capacity. This is the function of a medium access control (MAC) layer. The MAC layer receives data from a higher-layer protocol, typically the logical link control (LLC) layer, in the form of a block of data known as the MAC service data unit (MSDU) . In general, the MAC layer performs the following functions:

- On transmission, assemble data into a frame, known as a MAC protocol data unit (MPDU), with address and error-detection fields.
- On reception, disassemble frame and perform address recognition and error detection.
- Govern access to the LAN transmission medium.

The exact format of the MPDU differs somewhat for the various MAC protocols in use. In general, all of the MPDUs have a format similar to that of Figure 24.4. The fields of this frame are as follows:

- MAC Control: This field contains any protocol control information needed for the functioning of the MAC protocol. For example, a priority level could be indicated here.
- Destination MAC Address: The destination physical address on the LAN for this MPDU.
- Source MAC Address: The source physical address on the LAN for this MPDU.

<!-- PDF_PAGE: 1246 -->

# PDF p. 1246

- MAC Service Data Unit: The data from the next higher layer.
- CRC: The cyclic redundancy check field, also known as the Frame Check Sequence (FCS) field. This is an error-detecting code, such as that which is used in other data-link control protocols. The CRC is calculated based on the bits in the entire MPDU. The sender calculates the CRC and adds it to the frame. The receiver performs the same calculation on the incoming MPDU and compares that calculation to the CRC field in that incoming MPDU. If the two values do not match, then one or more bits have been altered in transit.

Figure 24.4 General IEEE 802 MPDU Format



The general I E E E 802 M P D U packet consists of the following three segments. Segment 1: M A C header, consisting of M A C control, destination M A C address, and source M A C address. Segment 2: M A C service data unit, or M S D U. Segment 3: M A C trailer, or C R C.

The fields preceding the MSDU field are referred to as the MAC header , and the field following the MSDU field is referred to as the MAC trailer . The header and trailer contain control information that accompany the data field and are used by the MAC protocol.

## Logical Link Control

In most data-link control protocols, the data-link protocol entity is responsible not only for detecting errors using the CRC, but for recovering from those errors by retransmitting damaged frames. In the LAN protocol architecture, these two functions are split between the MAC and logical link control (LLC) layers. The MAC layer is responsible for detecting errors and discarding any frames that contain errors. The LLC layer optionally keeps track of which frames have been successfully received and retransmits unsuccessful frames.

### Visual source notes

The MAC data unit labels control, source and destination addresses, payload, and a CRC trailer.

[Original PDF p. 1246 — asset-p1246-01 no Drive](https://drive.google.com/file/d/1jM1_3aLq5lGcS0omdiCNsLCj-SFm2VlG/view?usp=drivesdk) `Imagens/computer-security/asset-p1246-01.png` · [Original PDF p. 1246 — check-p1246 no Drive](https://drive.google.com/file/d/1DY0RjMc5EgQ6uaX2LlzAKg5rswcIeO8e/view?usp=drivesdk) `Imagens/computer-security/check-p1246.png`

<!-- PDF_PAGE: 1247 -->

# PDF p. 1247

## IEEE 802.11 Network Components and Architectural Model

Figure 24.5 illustrates the model developed by the 802.11 working group. The smallest building block of a wireless LAN is a basic service set (BSS), which consists of wireless stations executing the same MAC protocol and competing for access to the same shared wireless medium. A BSS may be isolated, or it may connect to a

backbone distribution system (DS) through an access point (AP) . The AP functions as a bridge and a relay point. In a BSS, client stations do not communicate directly with one another. Rather, if one station in the BSS wants to communicate with another station in the same BSS, the MAC frame is first sent from the originating station to the AP, then from the AP, to the destination station. Similarly, a MAC frame from a station in the BSS to a remote station is sent from the local station to the AP, then relayed by the AP, over the DS on its way to the destination station. The BSS generally corresponds to what is referred to as a cell in the literature. The DS can be a switch, a wired network, or a wireless network.

<!-- PDF_PAGE: 1248 -->

# PDF p. 1248

Figure 24.5 IEEE 802.11 Extended Service Set



The diagram consists of a distributed system that is attached to two access points namely A P 1 and A P 2. Access point 1 is connected to a basic service set, or B S S, consisting of workstations 2, 3, and 4. Access point 2 is connected to a second B S S consisting of stations 1, 6, 7, and 8.

When all the stations in the BSS are mobile stations that communicate directly with one another (not using an AP), the BSS is called an independent BSS (IBSS) . An IBSS is typically an ad hoc network. In an IBSS, the stations all communicate directly, and no AP is involved.

A simple configuration is shown in Figure 24.5 in which each station belongs to a single BSS; that is, each station is within wireless range only of other stations within the same BSS. It is also possible for two BSSs to overlap geographically, so that a single station could participate in more than one BSS. Furthermore, the association between a station and a BSS is dynamic. Stations may turn off, come within range, and go out of range.

### Visual source notes

Two infrastructure basic service sets share a distribution system through access points.

[Original PDF p. 1248 — asset-p1248-01 no Drive](https://drive.google.com/file/d/1yros7M4eEodG2-wKrXVL6rFR87mjj1Ck/view?usp=drivesdk) `Imagens/computer-security/asset-p1248-01.png` · [Original PDF p. 1248 — check-p1248 no Drive](https://drive.google.com/file/d/1mlWI-7Mcamv8hF4sddMbiM-ufhylGaFz/view?usp=drivesdk) `Imagens/computer-security/check-p1248.png`

<!-- PDF_PAGE: 1249 -->

# PDF p. 1249

An extended service set (ESS) consists of two or more basic service sets
interconnected by a distribution system. The ESS appears as a single logical
LAN to the LLC level.




                               Page 1249 of 1641

[Original PDF p. 1249 — check-p1249 no Drive](https://drive.google.com/file/d/1au5GPuGF-RXh4nLIlewJzerc_0-c2l45/view?usp=drivesdk) `Imagens/computer-security/check-p1249.png`

<!-- PDF_PAGE: 1250 -->

# PDF p. 1250

Page 1250 of 1641

[Original PDF p. 1250 — check-p1250 no Drive](https://drive.google.com/file/d/19AFb4kfv0XfrUz49jKGvmfZfSh8NY3Gt/view?usp=drivesdk) `Imagens/computer-security/check-p1250.png`

<!-- PDF_PAGE: 1251 -->

# PDF p. 1251

## IEEE 802.11 Services

IEEE 802.11 defines nine services that need to be provided by the wireless LAN to achieve functionality equivalent to that which is inherent to wired LANs. Table 24.2 lists the services and indicates two ways of categorizing them:

1. The service provider can be either the station or the DS. Station services are implemented in every 802.11 station, including AP stations. Distribution services are provided between BSSs; these services may be implemented in an AP or in another specialpurpose device attached to the distribution system.
2. Three of the services are used to control IEEE 802.11 LAN access and confidentiality. Six of the services are used to support delivery of MSDUs between stations. If the MSDU is too large to be transmitted in a single MPDU, it may be fragmented and transmitted in a series of MPDUs.

Table 24.2 IEEE 802.11 Services

| Service          | Provider            | Used to support         |
|------------------|---------------------|-------------------------|
| Association      | Distribution system | MSDU delivery           |
| Authentication   | Station             | LAN access and security |
| Deauthentication | Station             | LAN access and security |
| Disassociation   | Distribution system | MSDU delivery           |
| Distribution     | Distribution system | MSDU delivery           |
| Integration      | Distribution system | MSDU delivery           |
| MSDU delivery    | Station             | MSDU delivery           |
| Privacy          | Station             | LAN access and security |
| Reassociation    | Distribution system | MSDU delivery           |

Scroll right to view entire table

[Original PDF p. 1251 — check-p1251 no Drive](https://drive.google.com/file/d/1qn1-j3qkPySlE2ez4nAsBGkYo21bxUpx/view?usp=drivesdk) `Imagens/computer-security/check-p1251.png`

<!-- PDF_PAGE: 1252 -->

# PDF p. 1252

Following the IEEE 802.11 document, we next discuss the services in an order designed to clarify the operation of an IEEE 802.11 ESS network. MSDU delivery, which is the basic service, has already been mentioned. Services related to security are introduced in Section 24.3.

## Distribution of Messages Within a DS

The two services involved with the distribution of messages within a DS are distribution and integration. Distribution is the primary service used by stations to exchange MPDUs when the MPDUs must traverse the DS to get from a station in one BSS to a station in another BSS. For example, suppose a frame is to be sent from station 2 (STA 2) to station 7 (STA 7) in Figure 24.5. The frame is sent from STA 2 to AP 1, which is the AP for this BSS. The AP gives the frame to the DS, which has the job of directing the frame to the AP associated with STA 7 in the target BSS. AP 2 receives the frame and forward it to STA 7. How the message is transported through the DS is beyond the scope of the IEEE 802.11 standard.

If the two stations that are communicating are within the same BSS, then the distribution service logically goes through the single AP of that BSS.

The integration service enables transfer of data between a station on an IEEE 802.11 LAN and a station on an integrated IEEE 802.x LAN. The term integrated refers to a wired LAN that is physically connected to the DS and whose stations may be logically connected to an IEEE 802.11 LAN via the integration service. The integration service takes care of any address translation and media conversion logic required for the exchange of data.

## Association-Related Services

The primary purpose of the MAC layer is to transfer MSDUs between MAC entities; this purpose is fulfilled by the distribution service. For that service to function, it requires information about stations within the ESS that is provided by the association-related services. Before the distribution service can deliver data to or accept data from a station, that station must be associated . Before

<!-- PDF_PAGE: 1253 -->

# PDF p. 1253

looking at the concept of association, we need to describe the concept of mobility. The standard defines three transition types, based on mobility:

- No transition: A station of this type is either stationary, or moves only within the direct communication range of the communicating stations of a single BSS.
- BSS transition: This is defined as a station movement from one BSS to another BSS within the same ESS. In this case, delivery of data to the station requires that the addressing capability be able to recognize the new location of the station.
- ESS transition: This is defined as a station movement from a BSS in one ESS to a BSS within another ESS. This case is supported only in the sense that the station can move. Maintenance of upperlayer connections supported by 802.11 cannot be guaranteed. In fact, disruption of service is likely to occur.

To deliver a message within a DS, the distribution service needs to know where the destination station is located. Specifically, the DS needs to know the identity of the AP to which the message should be delivered in order for that message to reach the destination station. To meet this requirement, a station must maintain an association with the AP within its current BSS. Three services relate to this requirement:

- Association: Establishes an initial association between a station and an AP. Before a station can transmit or receive frames on a wireless LAN, its identity and address must be known. For this purpose, a station must establish an association with an AP within a particular BSS. The AP can then communicate this information to other APs within the ESS to facilitate routing and delivery of addressed frames.
- Reassociation: Enables an established association to be transferred from one AP to another, allowing a mobile station to move from one BSS to another.

<!-- PDF_PAGE: 1254 -->

# PDF p. 1254

•   Disassociation: A notification from either a station or an AP that
    an existing association is terminated. A station should give this
    notification before leaving an ESS or shutting down. However, the
    MAC management facility protects itself against stations that
    disappear without notification.




                       Page 1254 of 1641

[Original PDF p. 1254 — check-p1254 no Drive](https://drive.google.com/file/d/1XEtNfc6GxtLSazWR11B9HSl1IfIuu9fT/view?usp=drivesdk) `Imagens/computer-security/check-p1254.png`

<!-- PDF_PAGE: 1255 -->

# PDF p. 1255

## 24.4 IEEE 802.11i Wireless LAN Security

There are two characteristics of a wired LAN that are not inherent in a wireless LAN:

1. In order to transmit over a wired LAN, a station must be physically connected to the LAN. On the other hand, with a wireless LAN, any station within radio range of the other devices on the LAN can transmit. In a sense, there is a form of authentication with a wired LAN in that it requires some positive and presumably observable action to connect a station to a wired LAN.

2. Similarly, in order to receive a transmission from a station that is part of a wired LAN, the receiving station also must be attached to the wired LAN. On the other hand, with a wireless LAN, any station within radio range can receive. Thus, a wired LAN provides a degree of privacy, limiting reception of data to stations connected to the LAN.

These differences between wired and wireless LANs suggest the increased need for robust security services and mechanisms for wireless LANs. The original 802.11 specification included a set of security features for privacy and authentication that were quite weak. For privacy, 802.11 defined the Wired Equivalent Privacy (WEP) algorithm. The privacy portion of the 802.11 standard contained major weaknesses. Subsequent to the development of WEP, the 802.11i task group has developed a set of capabilities to address the WLAN security issues. In order to accelerate the introduction of strong security into WLANs, the Wi-Fi Alliance promulgated Wi-Fi Protected Access (WPA) as a Wi-Fi standard. WPA is a set of security mechanisms that eliminates most 802.11 security issues and was based on the current state of the 802.11i standard. The final form of the IEEE 802.11i standard is referred to as Robust Security Network (RSN) . The Wi-Fi Alliance certifies vendors in compliance with the full 802.11i specification under the WPA3 program.

<!-- PDF_PAGE: 1256 -->

# PDF p. 1256

## IEEE 802.11i Services

The 802.11i RSN security specification defines the following services:

- Authentication: A protocol is used to define an exchange between a user and an AS (authentication server) that provides mutual authentication and generates temporary keys to be used between the client and the AP over the wireless link.
- Access control 94 : This function enforces the use of the authentication function, routes the messages properly, and facilitates key exchange. It can work with a variety of authentication protocols.
- Privacy with message integrity: MAC-level data (e.g., an LLC PDU) are encrypted along with a message integrity code that ensures that the data have not been altered.

Figure 24.6a indicates the security protocols used to support these services, while Figure 24.6b lists the cryptographic algorithms used for these services.

<!-- PDF_PAGE: 1257 -->

# PDF p. 1257

Figure 24.6 Elements of IEEE 802.11i

CBC-MAC =

Cipher Block ChainingMessage Authentication Code (MAC)

CCM =

Counter Mode with Cipher Block Chaining Message Authentication Code

CCMP

Counter Mode with Cipher Block ChainingMAC Protocol

TKIP

Temporal Key Integrity Protocol



The diagrams employ the following definitions for services, protocols, and algorithms. C B C - M A C refers to cipher block chaining message authentication code (M A C), C C M refers to counter mode with cipher block chaining message authentication code, C C M P refers to counter mode with cipher block chaining M A C protocol, T K I P refers to temporal key integrity protocol.

Part (a): Services and Protocols . Initially, the robust security network, or R S N, has 3 components, with each component consisting of further two segments namely for services and protocols. Each segment of the three components is listed as follows. First component. Services, access control. Protocols, I E E E

### Visual source notes

The 802.11i figure groups the RSN services and cryptographic algorithms.

[Original PDF p. 1257 — asset-p1257-01 no Drive](https://drive.google.com/file/d/1kEgeQjGhtKl0hZXW9_miedNExhy_wXh5/view?usp=drivesdk) `Imagens/computer-security/asset-p1257-01.png` · [Original PDF p. 1257 — check-p1257 no Drive](https://drive.google.com/file/d/1moxiW4npp909gPAAM5yGXzikFQeHma4M/view?usp=drivesdk) `Imagens/computer-security/check-p1257.png`

<!-- PDF_PAGE: 1258 -->

# PDF p. 1258

802.1 port-based access control. Second component. Services, authentication, and key generation. Protocols, extensible authentication protocol (E A P). Third component. Services, confidentiality, data origin authentication and integrity, and replay protection. Protocols, T K I P and C C M P.

Part (b): Cryptographic Algorithms . The R S N can also be divided into three components with each component consisting of further two segments namely for services and algorithms. First component. Services, confidentiality. Algorithms, T K I P (R C 4), C C M (A E S - C T R), N I S T key wrap. Second component. Services, Integrity, and Data Origin Authentication. Algorithms, H M A C - S H A - 1, H M A C - M D 5, T K I P (Michael M I C), C C M (A E S - C B C - M A C). Third component. Services, key generation. Algorithms, H M A C - S H A - 1, R F C 1750.

<!-- PDF_PAGE: 1259 -->

# PDF p. 1259

## IEEE 802.11i Phases of Operation

The operation of an IEEE 802.11i RSN can be broken down into five distinct phases. The exact nature of the phases will depend on the configuration and the endpoints of the communication. Possibilities include (see Figure 24.5):

1. Two wireless stations in the same BSS communicating via the access point for that BSS.
2. Two wireless stations (STAs) in the same ad hoc IBSS communicating directly with each other.
3. Two wireless stations in different BSSs communicating via their respective APs across a distribution system.
4. A wireless station communicating with an end station on a wired network via its AP and the distribution system.

IEEE 802.11i security is concerned only with secure communication between the STA and its AP. In case 1 in the preceding list, secure communication is assured if each STA establishes secure communications with the AP. Case 2 is similar with the AP functionality residing in the STA. For case 3, security is not provided across the distribution system at the level of IEEE 802.11 but only within each BSS. End-to-end security (if required) must be provided at a higher layer. Similarly, in case 4, security is only provided between the STA and its AP.

With these considerations in mind, Figure 24.7 depicts the five phases of operation for an RSN and maps them to the network components involved. One new component is the authentication server (AS). The rectangles indicate the exchange of sequences of MPDUs. The five phases are defined as follows:

- Discovery: An AP uses messages called Beacons and Probe Responses to advertise its IEEE 802.11i security policy. The STA uses these to identify an AP for a WLAN with which it wishes to communicate. The STA associates with the AP, which it uses to

<!-- PDF_PAGE: 1260 -->

# PDF p. 1260

- select the cipher suite and authentication mechanism when the Beacons and Probe Responses present a choice.
- Authentication: During this phase, the STA and AS prove their identities to each other. The AP blocks nonauthentication traffic between the STA and AS until the authentication transaction is successful. The AP does not participate in the authentication transaction other than forwarding traffic between the STA and AS.
- Key management: The AP and the STA perform several operations that cause cryptographic keys to be generated and placed on the AP and the STA. Frames are exchanged only between the AP and STA.
- Protected data transfer: Frames are exchanged between the STA and the end station through the AP. As denoted by the shading and the encryption module icon, secure data transfer occurs between the STA and the AP only; security is not provided end-to-end.
- Connection termination: The AP and STA exchange frames. During this phase, the secure connection is torn down and the connection is restored to the original state.

<!-- PDF_PAGE: 1261 -->

# PDF p. 1261

Figure 24.7 IEEE 802.11i Phases of Operation



AS

End Station

I E E 802.11 i consists of 5 phases of operation. Phase 1 - discovery, which involves a workstation and an access point. Phase 2 - authentication, which involves a workstation, an access point, and an authentication server. Phase 3 key management, which involves a workstation and an access point. Phase 4 protected data transfer, which involves a workstation, access point, authentication server, and end station, with a key controlling the connection between the workstation and access point. Phase 5 - connection termination, which also involves a workstation and an access point.

### Visual source notes

The 802.11i operational phases are discovery, authentication, key management, protected data transfer, and termination.

[Original PDF p. 1261 — asset-p1261-01 no Drive](https://drive.google.com/file/d/1lSUVrCvNG9HpcCY1F-ROXy46WKxEiSZb/view?usp=drivesdk) `Imagens/computer-security/asset-p1261-01.png` · [Original PDF p. 1261 — check-p1261 no Drive](https://drive.google.com/file/d/1rrdKfhb6YN0b5_zjUXSTEAloqArPaWm4/view?usp=drivesdk) `Imagens/computer-security/check-p1261.png`

<!-- PDF_PAGE: 1262 -->

# PDF p. 1262

Page 1262 of 1641

[Original PDF p. 1262 — check-p1262 no Drive](https://drive.google.com/file/d/1Jj4vg6nnMgY-OVS5B4BOkUxbEEHkY94t/view?usp=drivesdk) `Imagens/computer-security/check-p1262.png`

<!-- PDF_PAGE: 1263 -->

# PDF p. 1263

Discovery Phase
We now look in more detail at the RSN phases of operation, beginning with
the discovery phase, which is illustrated in the upper portion of Figure 24.8.
The purpose of this phase is for an STA and an AP to recognize each other,
agree on a set of security capabilities, and establish an association for future
communication using those security capabilities.

Figure 24.8 IEEE 802.11i Phases of Operation: Capability Discovery,
Authentication, and Association




The working of the given phases involves a workstation, access point (A P), and
authentication server (A S). First, the station sends a probe request to the A P in
order to join the network. The A P returns a probe response to the station, with a
possible security parameter based on security capabilities set per the security
policy. The station then sends an open system authentication request to perform
a null authentication to the A P, and the A P performs the null authentication by
                                 Page 1263 of 1641

### Visual source notes

The figure shows connection setup and authentication with 802.1X gating access to the controlled port.

[Original PDF p. 1263 — asset-p1263-01 no Drive](https://drive.google.com/file/d/1bxWywJYPzrU228cxtJhibaKV-EXXoQ6E/view?usp=drivesdk) `Imagens/computer-security/asset-p1263-01.png` · [Original PDF p. 1263 — check-p1263 no Drive](https://drive.google.com/file/d/1_5jwPwpz14nwC76g-sBoXVb75odMINtk/view?usp=drivesdk) `Imagens/computer-security/check-p1263.png`

<!-- PDF_PAGE: 1264 -->

# PDF p. 1264

sending an open system authentication response. When this process is complete,
the station sends a request to associate with A P with security parameters, and
the A P sends the associated security parameters to the station. The station then
sets selected security parameters, and the 802.1 X controlled port is blocked. At
this time, the A P sends an 802.1 x E A P request to the station, and the station
returns a corresponding response, leading the A P to send an access or E A P
request to the A S. Subsequently the extensible authentication protocol
exchange engages the station, A P, and A S. The A S sends the accept message
or E A P success key material to the A P, and the A P sends the 802.1 x E A P
success message to the station. After the station receives this message, the 802.1
X controlled port between the station and A P is blocked.

Security Capabilities

During this phase, the STA and AP decide on specific techniques in the
following areas:

         •   Confidentiality and MPDU integrity protocols for protecting
             unicast traffic (traffic only between this STA and AP)
         •   Authentication method
         •   Cryptography key management approach
Confidentiality and integrity protocols for protecting multicast/broadcast
traffic are dictated by the AP since all STAs in a multicast group must use the
same protocols and ciphers. The specification of a protocol, along with the
chosen key length (if variable), is known as a cipher suite. The options for the
confidentiality and integrity cipher suite are:

         •   Wired Equivalent Privacy (WEP), with either a 40-bit or 104-bit
             key, which allows backward compatibility with older IEEE 802.11
             implementations
         •   Temporal Key Integrity Protocol (TKIP)
         •   Counter Mode-CBC MAC Protocol (CCMP)
         •   Vendor-specific methods
The other negotiable suite is the authentication and key management (AKM)
suite, which defines (1) the means by which the AP and STA perform mutual

                                Page 1264 of 1641

[Original PDF p. 1264 — check-p1264 no Drive](https://drive.google.com/file/d/1Sjzpu7ISqGmvW0LI_NbrTs18l_GZG9-V/view?usp=drivesdk) `Imagens/computer-security/check-p1264.png`

<!-- PDF_PAGE: 1265 -->

# PDF p. 1265

authentication and (2) the means for deriving a root key from which other keys
may be generated. The possible AKM suites are:

        •   IEEE 802.1X
        •   Pre-shared key (no explicit authentication takes place and mutual
            authentication is implied if the STA and AP share a unique secret
            key)
        •   Vendor-specific methods
MPDU Exchange

The discovery phase consists of three exchanges:

        •   Network and security capability discovery: During this
            exchange, STAs discover the existence of a network with which to
            communicate. The AP either periodically broadcasts its security
            capabilities (not shown in figure), indicated by RSN IE (Robust
            Security Network Information Element), in a specific channel
            through the Beacon frame or responds to a station’s Probe Request
            through a Probe Response frame. A wireless station may discover
            available access points and corresponding security capabilities by
            either passively monitoring the Beacon frames or actively probing
            every channel.
        •   Open system authentication: The purpose of this frame
            sequence, which provides no security, is simply to maintain
            backward compatibility with the IEEE 802.11 state machine as
            implemented in existing IEEE 802.11 hardware. In essence, the
            two devices (STA and AP) simply exchange identifiers.
        •   Association: The purpose of this stage is to agree on a set of
            security capabilities to be used. The STA then sends an
            Association Request frame to the AP. In this frame, the STA
            specifies one set of matching capabilities (one authentication and
            key management suite, one pairwise cipher suite, and one group-
            key cipher suite) from among those advertised by the AP. If there

                               Page 1265 of 1641

[Original PDF p. 1265 — check-p1265 no Drive](https://drive.google.com/file/d/12Q0EPWMGWR0C74bsWiUCGcZbF7YoZoaI/view?usp=drivesdk) `Imagens/computer-security/check-p1265.png`

<!-- PDF_PAGE: 1266 -->

# PDF p. 1266

is no match in capabilities between the AP and the STA, the AP refuses the Association Request. The STA blocks it too in case it has associated with a rogue AP or someone is inserting frames illicitly on its channel. As shown in Figure 24.8, the IEEE 802.1X controlled ports are blocked, and no user traffic goes beyond the AP. The concept of blocked ports is explained subsequently.

<!-- PDF_PAGE: 1267 -->

# PDF p. 1267

Page 1267 of 1641

[Original PDF p. 1267 — check-p1267 no Drive](https://drive.google.com/file/d/1TuqK_P_lcHm0ho8gMsmEM1XIBMqY_rJp/view?usp=drivesdk) `Imagens/computer-security/check-p1267.png`

<!-- PDF_PAGE: 1268 -->

# PDF p. 1268

Authentication Phase
As was mentioned, the authentication phase enables mutual authentication
between an STA and an authentication server located in the DS.
Authentication is designed to allow only authorized stations to use the network
and to provide the STA with assurance that it is communicating with a
legitimate network.

IEEE 802.1X Access Control Approach
IEEE 802.11i makes use of another standard that was designed to provide
access control functions for LANs. The standard is IEEE 802.1X, Port-Based
Network Access Control. The authentication protocol that is used, the
Extensible Authentication Protocol (EAP), is defined in the IEEE 802.1X
standard. IEEE 802.1X uses the terms supplicant, authenticator,
and authentication server. In the context of an 802.11 WLAN, the first two
terms correspond to the wireless station and the AP. The AS is typically a
separate device on the wired side of the network (i.e., accessible over the DS)
but could also reside directly on the authenticator.

Until the AS authenticates a supplicant (using an authentication protocol), the
authenticator only passes control and authentication messages between the
supplicant and the AS; the 802.1X control channel is unblocked, but the
802.11 data channel is blocked. Once a supplicant is authenticated and keys
are provided, the authenticator can forward data from the supplicant subject to
predefined access control limitations for the supplicant to the network. Under
these circumstances, the data channel is unblocked.

As indicated in Figure 24.9, 802.1X uses the concepts of controlled and
uncontrolled ports. Ports are logical entities defined within the authenticator
and refer to physical network connections. For a WLAN, the authenticator (the
AP) may have only two physical ports: one connecting to the DS and one for
wireless communication within its BSS. Each logical port is mapped to one of
these two physical ports. An uncontrolled port allows the exchange of PDUs
between the supplicant and the other AS regardless of the authentication state

                                Page 1268 of 1641

[Original PDF p. 1268 — check-p1268 no Drive](https://drive.google.com/file/d/1O00VkyCrNioXqiZviKyhStOi4-n3i1FA/view?usp=drivesdk) `Imagens/computer-security/check-p1268.png`

<!-- PDF_PAGE: 1269 -->

# PDF p. 1269

of the supplicant. A controlled port allows the exchange of PDUs between a
supplicant and other systems on the LAN only if the current state of the
supplicant authorizes such an exchange.

Figure 24.9 802.1X Access Control




The access point represents the center of the diagram. The access point communicates with
the authentication server via an uncontrolled port. However, controlled ports connect the
access point to the D S and other wireless stations on the B S S.

The 802.1X framework with an upper-layer authentication protocol fits nicely
with a BSS architecture that includes a number of wireless stations and an AP.
However, for an IBSS, there is no AP. For an IBSS, 802.11i provides a more
complex solution that, in essence, involves pairwise authentication between
stations on the IBSS.

MPDU Exchange
The lower part of Figure 24.8 shows the MPDU exchange dictated by IEEE
802.11 for the authentication phase. We can think of authentication phase as
consisting of the following three phases:




                                    Page 1269 of 1641

### Visual source notes

The access point uses controlled and uncontrolled paths with an authentication server.

[Original PDF p. 1269 — asset-p1269-01 no Drive](https://drive.google.com/file/d/15TJ03idjpl8-3JGBI6HHmUeGXaWjEo-m/view?usp=drivesdk) `Imagens/computer-security/asset-p1269-01.png` · [Original PDF p. 1269 — check-p1269 no Drive](https://drive.google.com/file/d/1jviSxsbUURBif49I3EdxRVmNyuI8FBSG/view?usp=drivesdk) `Imagens/computer-security/check-p1269.png`

<!-- PDF_PAGE: 1270 -->

# PDF p. 1270

- Connect to AS: The STA sends a request to its AP (the one with which it has an association) for connection to the AS. The AP acknowledges this request and sends an access request to the AS.
- EAP exchange: This exchange authenticates the STA and AS to each other. A number of alternative exchanges are possible as explained subsequently.
- Secure key delivery: Once authentication is established, the AS generates an authentication, authorization, and accounting key (AAAK) 95 , and sends it to the STA. As explained subsequently, all the cryptographic keys needed by the STA for secure communication with its AP are generated from this AAAK. IEEE 802.11i does not prescribe a method for secure delivery of the AAAK but relies on EAP for this. Whatever method is used, it involves the transmission of an MPDU containing an encrypted AAAK from the AS via the AP to the STA.

## EAP Exchange

As mentioned, there are a number of possible EAP exchanges that can be used during the authentication phase. Typically, the message flow between STA and AP employs the EAP over LAN (EAPOL) protocol, and the message flow between the AP and AS uses the Remote Authentication Dial In User Service (RADIUS) protocol, although other options are available for both STA-to-AP and AP-to-AS exchanges. NIST SP 800-97 ( Establishing Wireless Robust Security Networks: A Guide to IEEE 802.11i , February 2007) provides the following summary of the authentication exchange using EAPOL and RADIUS:

1. The EAP exchange begins with the AP issuing an EAPRequest/Identity frame to the STA.
2. The STA replies with an EAP-Response/Identity frame, which the AP receives over the uncontrolled port. The packet is then encapsulated in RADIUS over EAP and passed on to the RADIUS server as a RADIUS-Access-Request packet.

<!-- PDF_PAGE: 1271 -->

# PDF p. 1271

3. The AAA server replies with a RADIUS-Access-Challenge packet, which is then passed on to the STA as an EAP-Request. This request is of the appropriate authentication type and contains relevant challenge information.
4. The STA formulates an EAP-Response message and sends it to the AS. The response is translated by the AP into a Radius-AccessRequest with the response to the challenge as a data field. Steps 3 and 4 may be repeated multiple times, depending on the EAP method in use. For TLS tunneling methods, it is common for authentication to require 10-20 round trips.
5. The AAA server grants access with a Radius-Access-Accept packet. The AP issues an EAP-Success frame. (Some protocols require confirmation of the EAP success inside the TLS tunnel for authenticity validation.) The controlled port is authorized, and the user may begin to access the network.

Note from Figure 24.8 that the AP controlled port is still blocked to general user traffic. Although the authentication is successful, the ports remain blocked until the temporal keys are installed in the STA and AP, which occurs during the 4-way handshake.

<!-- PDF_PAGE: 1272 -->

# PDF p. 1272

## Key Management Phase

During the key management phase, a variety of cryptographic keys are generated and distributed to STAs. There are two types of keys: pairwise keys used for communication between an STA and an AP and group keys used for multicast communication. Figure 24.10, based on NIST SP 800-97, shows the two key hierarchies, and Table 24.3 defines the individual keys.

Figure 24.10 IEEE 802.11i Key Hierarchies

Part (a): Two paths lead to the pairwise primary key, or P P K given as follows. The out-of-hand method path extends from a pre-shared key or P S K of size 256 bits, with no modification, and the E A P method path for E A P authentication



### Visual source notes

The key hierarchy diagram distinguishes pairwise keys, group keys, and the keys used for different protections.

[Original PDF p. 1272 — asset-p1272-01 no Drive](https://drive.google.com/file/d/1Go_VuvHfEm0wxkyt6iPdNi6KSo6_4Hev/view?usp=drivesdk) `Imagens/computer-security/asset-p1272-01.png` · [Original PDF p. 1272 — check-p1272 no Drive](https://drive.google.com/file/d/1IELDMNd5m6-9ej-d_UYV6Ylr2TRgJ9VN/view?usp=drivesdk) `Imagens/computer-security/check-p1272.png`

<!-- PDF_PAGE: 1273 -->

# PDF p. 1273

leads from the A A A keys of size greater than or equals 256 bits, with possible truncation. Generally, these keys are user-defined cryptoids. Following E A P authentication or P S K, 256 bits pass from the P P K to the pairwise transient key, or P T K, via the pseudo-random function (P R F) using H M A C - S H A - 1. Three paths with no modification then diverge from the P T K, with 384 bits for C C M P and 512 bits for T K I P. The first path leads to the E A P O L key confirmation key, or K C K, of length 128 bits. The second path leads to the E A P O L key encryption key, or K E K, of length 128 bits, and the third path leads to the temporal key, or T K, of length 128 bits for C C M P and length 256 bits for T K I P. The K C K, K E K, and T K are components of the P T K.

Part (b): A single path leads from the group primary key, or G P K, generated by the A S to the group temporal key, or G T K. The G P K is of length 256 bits, and it changes periodically or if compromised. The path depends on the P R F, and the G T K can have the following varied lengths. 40 bits and 104 bits for W E P, 128 bits for C C M P, and 256 bits for T K I P. The G T L changes based on policy, disassociation, and deauthentication.

Table 24.3 IEEE 802.11i Keys for Data Confidentiality and Integrity Protocols

| Abbreviation   | Name                                              | Description/Purpose                                                                                         | Size (bits)   | Type                         |
|----------------|---------------------------------------------------|-------------------------------------------------------------------------------------------------------------|---------------|------------------------------|
| AAA Key        | Authentication, Accounting, and Authorization Key | Used to derive the PPK. Used with the IEEE 802.1X authentication and key management approach. Same as MMSK. | ≥ 256 ≥ 256   | Key generation key, root key |
| PSK            | Pre-Shared Key                                    | Becomes the PPK in pre- shared key environments.                                                            | 256           | Key generation key, root key |
| PPK            | Pairwise Primary Key                              | Used with other inputs to derive the PTK.                                                                   | 256           | Key generation key           |
| GPK            | Group Primary Key                                 | Used with other inputs to derive the GTK.                                                                   | 128           | Key generation key           |

[Original PDF p. 1273 — check-p1273 no Drive](https://drive.google.com/file/d/1DOb6kX-jUspn-tta5YodQ22cZ4WA0lBB/view?usp=drivesdk) `Imagens/computer-security/check-p1273.png`

<!-- PDF_PAGE: 1274 -->

# PDF p. 1274

| PTK       | Pairwise Transient Key       | Derived from the PPK. Comprises the EAPOL- KCK, EAPOL-KEK, and TK and (for TKIP) the MIC key.                        | 512 (TKIP) 384 (CCMP)               | Composite key                  |
|-----------|------------------------------|----------------------------------------------------------------------------------------------------------------------|-------------------------------------|--------------------------------|
| TK        | Temporal Key                 | Used with TKIP or CCMP to provide confidentiality and integrity protection for unicast user traffic.                 | 256 (TKIP) 128 (CCMP)               | Traffic key                    |
| GTK       | Group Temporal Key           | Derived from the GPK. Used to provide confidentiality and integrity protection for multicast/broadcast user traffic. | 256 (TKIP) 128 (CCMP) 40, 104 (WEP) | Traffic key                    |
| MIC Key   | Message Integrity Code Key   | Used by TKIP's Michael MIC to provide integrity protection of messages.                                              | 64                                  | Message integrity key          |
| EAPOL-KCK | EAPOL-Key Confirmation Key   | Used to provide integrity protection for key material distributed during the 4- way handshake.                       | 128                                 | Message integrity key          |
| EAPOL-KEK | EAPOL-Key Encryption Key     | Used to ensure the confidentiality of the GTK and other key material in the 4-way handshake.                         | 128                                 | Traffic key/key encryption key |
| WEP Key   | Wired Equivalent Privacy Key | Used with WEP.                                                                                                       | 40, 104                             | Traffic key                    |

<!-- PDF_PAGE: 1275 -->

# PDF p. 1275

Pairwise Keys
Pairwise keys are used for communication between a pair of devices,
typically between an STA and an AP. These keys form a hierarchy
beginning with a primary key from which other keys are derived
dynamically and used for a limited period of time.

At the top level of the hierarchy are two possibilities. A pre-shared key
(PSK) is a secret key shared by the AP and a STA and installed in some
fashion outside the scope of IEEE 802.11i. The other alternative is
the authentication, authorization, and accounting key (AAAK), which is
generated using the IEEE 802.1X protocol during the authentication
phase as described previously. The actual method of key generation
depends on the details of the authentication protocol used. In either
case (PSK or AAAK), there is a unique key shared by the AP with each
STA with which it communicates. All the other keys derived from this
primary key are also unique between an AP and an STA. Thus, each STA,
at any time, has one set of keys as depicted in the hierarchy of Figure
24.10a, while the AP has one set of such keys for each of its STAs.

The pairwise primary key (PPK) is derived from the primary key. If a PSK
is used, then the PSK is used as the PPK; if an AAAK is used, then the
PPK is derived from the AAAK by truncation (if necessary). By the end of
the authentication phase, marked by the 802.1x EAP Success message
(see Figure 24.8), both the AP and the STA have a copy of their shared
PPK.

The PPK is used to generate the pairwise transient key (PTK), which in
fact consists of three keys to be used for communication between an
STA and an AP after they have been mutually authenticated. To derive
the PTK, the HMAC-SHA-1 function is applied to the PPK, the MAC
addresses of the STA and AP, and nonces generated when needed.
Using the STA and AP addresses in the generation of the PTK provides



                             Page 1275 of 1641

[Original PDF p. 1275 — check-p1275 no Drive](https://drive.google.com/file/d/1aJ-v-3JaCAeq06zrQPTuHdE3clRbX-Z7/view?usp=drivesdk) `Imagens/computer-security/check-p1275.png`

<!-- PDF_PAGE: 1276 -->

# PDF p. 1276

protection against session hijacking and impersonation; using nonces
provides additional random keying material.

The three parts of the PTK are as follows:

        •   EAP Over LAN (EAPOL) Key Confirmation Key (EAPOL-
            KCK): Supports the integrity and data origin authenticity of
            STA-to-AP control frames during operational setup of an
            RSN. It also performs an access control function: proof-of-
            possession of the PPK. An entity that possesses the PPK is
            authorized to use the link.
        •   EAPOL Key Encryption Key (EAPOL-KEK): Protects the
            confidentiality of keys and other data during some RSN
            association procedures.
        •   Temporal Key (TK): Provides the actual protection for user
            traffic.
Group Keys
Group keys are used for multicast communication in which one STA
sends MPDUs to multiple STAs. At the top level of the group key
hierarchy is the group primary key (GPK). The GPK is a key-generating
key used with other inputs to derive the group temporal key (GTK).
Unlike the PTK, which is generated using material from both AP and
STA, the GTK is generated by the AP and transmitted to its associated
STAs. Exactly how this GTK is generated is undefined. IEEE 802.11i,
however, requires that its value is computationally indistinguishable
from random. The GTK is distributed securely using the pairwise keys
that are already established. The GTK is changed every time a device
leaves the network.

Pairwise Key Distribution
The upper part of Figure 24.11 shows the MPDU exchange for
distributing pairwise keys. This exchange is known as the 4-way

                              Page 1276 of 1641

[Original PDF p. 1276 — check-p1276 no Drive](https://drive.google.com/file/d/1Whx2ZQj7y3n7RoN84imyp-dajKmtDGTz/view?usp=drivesdk) `Imagens/computer-security/check-p1276.png`

<!-- PDF_PAGE: 1277 -->

# PDF p. 1277

handshake. The STA and AP use this handshake to confirm the
existence of the PPK, verify the selection of the cipher suite, and derive
a fresh PTK for the following data session. The four parts of the
exchange are as follows:

   •               Message includes the MAC address of the AP and a nonce (Anonce).
   •               The STA generates its own nonce (Snonce) and uses both nonces and both
       MAC addresses plus the PPK to generate a PTK. The STA then sends a message
       containing its MAC address and Snonce, enabling the AP to generate the same PTK.
       This message includes a message integrity code (MIC)96 using HMAC-MD5 or
       HMAC-SHA-1-128. The key used with the MIC is KCK.
   •               The AP is now able to generate the PTK. The AP then sends a message to
       the STA containing the same information as in the first message, but this time
       including a MIC.
   •               This is merely an acknowledgment message again protected by a MIC.




                                   Page 1277 of 1641

[Original PDF p. 1277 — check-p1277 no Drive](https://drive.google.com/file/d/1Zg5FmatWxfHwoRegxUX4UJrKMMxBYkcw/view?usp=drivesdk) `Imagens/computer-security/check-p1277.png`

<!-- PDF_PAGE: 1278 -->

# PDF p. 1278

Figure 24.11 IEEE 802.11i Phases of Operation: 4-Way Handshake and Group Key Handshake



- Message includes the MAC address of the AP and a nonce (Anonce).
- The STA generates its own nonce (Snonce) and uses both nonces and both MAC addresses plus the PPK to generate a PTK. The STA then sends a message containing its MAC address and Snonce, enabling the AP to generate the same PTK. This message includes a message integrity code (MIC) 96  using HMAC-MD5 or HMAC-SHA-1128. The key used with the MIC is KCK.

### Visual source notes

The key management diagram shows the four-way and group key handshakes for the presented protocol.

[Original PDF p. 1278 — asset-p1278-01 no Drive](https://drive.google.com/file/d/1cDmjvPKsTwnTqRUAGVQi22d1WT3Vkv04/view?usp=drivesdk) `Imagens/computer-security/asset-p1278-01.png` · [Original PDF p. 1278 — check-p1278 no Drive](https://drive.google.com/file/d/1mt_dZU9_yjfiGeKkXSirb0PyvBylwTU-/view?usp=drivesdk) `Imagens/computer-security/check-p1278.png`

<!-- PDF_PAGE: 1279 -->

# PDF p. 1279

•            The AP is now able to generate the PTK. The AP then sends a
    message to the STA containing the same information as in the first
    message, but this time including a MIC.
•            This is merely an acknowledgment message again protected by
    a MIC.




                           Page 1279 of 1641

[Original PDF p. 1279 — check-p1279 no Drive](https://drive.google.com/file/d/1lpRJpA8sL7J6Qi4prQ2dc65DF99L_pB3/view?usp=drivesdk) `Imagens/computer-security/check-p1279.png`

<!-- PDF_PAGE: 1280 -->

# PDF p. 1280

## Protected Data Transfer Phase

IEEE 802.11i defines two schemes for protecting data transmitted in 802.11 MPDUs: the Temporal Key Integrity Protocol (TKIP) and the Counter ModeCBC MAC Protocol (CCMP).

## TKIP

The Temporal Key Integrity Protocol (TKIP) is designed to require only software changes to devices that are implemented with the older wireless LAN security approach called Wired Equivalent Privacy (WEP). TKIP provides two services:

- Message integrity: TKIP adds a message integrity code to the 802.11 MAC frame after the data field. The MIC is generated by an algorithm, called Michael , that computes a 64-bit value using as input the source and destination MAC address values and the data field, plus key material.
- Data confidentiality: Data confidentiality is provided by encrypting the MPDU plus MIC value using RC4.

The 256-bit TK (see Figure 24.10) is employed as follows. Two 64-bit keys are used with the Michael message digest algorithm to produce a message integrity code. One key is used to protect STA-to-AP messages, and the other key is used to protect AP-to-STA messages. The remaining 128 bits are truncated to generate the RC4 key used to encrypt the transmitted data.

For additional protection, a monotonically increasing TKIP sequence counter (TSC) is assigned to each frame. The TSC serves two purposes. First, the TSC is included with each MPDU and is protected by the MIC to protect against replay attacks. Second, the TSC is combined with the session TK to produce a dynamic encryption key that changes with each transmitted MPDU, thus making cryptanalysis more difficult.

<!-- PDF_PAGE: 1281 -->

# PDF p. 1281

## CCMP

The Counter Mode-CBC MAC Protocol (CCMP) is intended for newer IEEE 802.11 devices that are equipped with the hardware to support this scheme. As with TKIP, CCMP provides two services:

- Message integrity: CCMP uses the cipher block chaining message authentication code (CBC-MAC), described in Chapter 20.
- Data confidentiality: CCMP uses the CTR block cipher mode of operation with AES for encryption. CTR is described in Chapter 20.

The same 128-bit AES key is used for both integrity and confidentiality. The scheme uses a 48-bit packet number to construct a nonce to prevent replay attacks.

<!-- PDF_PAGE: 1282 -->

# PDF p. 1282

## The IEEE 802.11i Pseudorandom Function

At a number of places in the IEEE 802.11i scheme, a pseudorandom function (PRF) is used. For example, it is used to generate nonces, to expand pairwise keys, and to generate the GTK. Best security practice dictates that different pseudorandom number streams be used for these different purposes. However, for implementation efficiency, we would like to rely on a single pseudorandom number generator function.

The PRF is built on the use of HMAC-SHA-1 to generate a pseudorandom bit stream. Recall that HMAC-SHA-1 takes a message (block of data) and a key of length at least 160 bits and produces a 160-bit hash value. SHA-1 has the property that the change of a single bit of the input produces a new hash value with no apparent connection to the preceding hash value. This property is the basis for pseudorandom number generation.

The IEEE 802.11i PRF takes four parameters as input and produces the desired number of random bits. The function is of the form PRF( K , A , B , Len ), where

```
K = a secret key A = a text string specific to the application (e.g., nonce generation or pairwise key expansion) B = some data specific to each case Len = desired number of pseudorandom bits.
```

For example, for the pairwise transient key for CCMP:

```
). PTK = PRF(PPK, "Pairwise key expansion,'
```

So, in this case, the parameters are:

```
K = PPK A = the text string "Pairwise key expansion' B = a sequence of bytes formed by concatenating the two MAC addresses and the two nonces Len = 384 bits.
```

Similarly, a nonce is generated by:

### Visual source notes

The notation panel identifies the PRF secret key, application label, input data, and output length.

The original uses a second rendering of the PRF notation.

The pairwise key expansion example identifies the PRF label, concatenated addresses and nonces, and a 384-bit output.

The source repeats the pairwise key expansion notation image.

[Original PDF p. 1282 — asset-p1282-01 no Drive](https://drive.google.com/file/d/1r-wNFcQ2z_hoOQlXuW-FaC5ryBmYAqP_/view?usp=drivesdk) `Imagens/computer-security/asset-p1282-01.png` · [Original PDF p. 1282 — asset-p1282-02 no Drive](https://drive.google.com/file/d/1yt3zepdN6z_krQBk6w14XtKBmjbE6Bon/view?usp=drivesdk) `Imagens/computer-security/asset-p1282-02.png` · [Original PDF p. 1282 — asset-p1282-03 no Drive](https://drive.google.com/file/d/1djh0HYmcG8UEADr2u-CW6WSif4--8zg5/view?usp=drivesdk) `Imagens/computer-security/asset-p1282-03.png` · [Original PDF p. 1282 — asset-p1282-04 no Drive](https://drive.google.com/file/d/1Z_2DdsWsiyO4G1mmNeq88AsvrZzAneJw/view?usp=drivesdk) `Imagens/computer-security/asset-p1282-04.png` · [Original PDF p. 1282 — check-p1282 no Drive](https://drive.google.com/file/d/1xMUEsRcTHPJoItuGLII6KZUrwM0LStEB/view?usp=drivesdk) `Imagens/computer-security/check-p1282.png`

<!-- PDF_PAGE: 1283 -->

# PDF p. 1283

```
Nonce = PRF(Random Number, "Init Counter," MAC ∥ Time, 256)
```

where Time is a measure of the network time known to the nonce generator. The group temporal key is generated by:

Figure 24.12 illustrates the function PRF( K , A , B , Len ). The parameter K serves as the key input to HMAC. The message input consists of four items concatenated together: the parameter A , a byte with value 0, the parameter B , and a counter i . The counter is initialized to 0. The HMAC algorithm is run once, producing a 160-bit hash value. If more bits are required, HMAC is run again with the same inputs except that i is incremented each time until the necessary number of bits is generated. We can express the logic as:

```
PRF(K, A, B, Len) R ← null string for i ← 0 to ((Len + 159)/160 - 1) do R ← R ∥ HMAC-SHA-1(K, A ∥ 0 ∥ B ∥ Return Truncate-to-Len(R, Len)
```

```
i)
```

Figure 24.12 IEEE 802.11i Pseudorandom Function



### Visual source notes

The keyed pseudorandom function diagram shows how HMAC consumes the label, data, and counter for each iteration.

[Original PDF p. 1283 — asset-p1283-01 no Drive](https://drive.google.com/file/d/17q4PtBzZ_Y8r9mo_HpgUMAZU6squzbz8/view?usp=drivesdk) `Imagens/computer-security/asset-p1283-01.png` · [Original PDF p. 1283 — check-p1283 no Drive](https://drive.google.com/file/d/1ikgwJBDEW3px_G7b5VuSa8W7128KiTWo/view?usp=drivesdk) `Imagens/computer-security/check-p1283.png`

<!-- PDF_PAGE: 1284 -->

# PDF p. 1284

## 24.5 Key Terms, Review Questions, and Problems

## Key Terms

```
4-way handshake access point (AP) basic service set (BSS) Counter Mode-CBC MAC Protocol (CCMP) distribution system (DS) extended service set (ESS) group keys IEEE 802.1X IEEE 802.11 IEEE 802.11i independent BSS (IBSS) logical link control (LLC) medium access control (MAC) MAC header MAC protocol data unit (MPDU) MAC service data unit (MSDU) MAC trailer message integrity code (MIC) Michael pairwise keys physical layer pseudorandom function (PRF)
```

<!-- PDF_PAGE: 1285 -->

# PDF p. 1285

Robust Security Network (RSN)
Temporal Key Integrity Protocol (TKIP)
Wi-Fi
Wi-Fi (Wireless Fidelity) Alliance
Wi-Fi Protected Access (WPA)
Wired Equivalent Privacy (WEP)
wireless LAN (WLAN)




                    Page 1285 of 1641

[Original PDF p. 1285 — check-p1285 no Drive](https://drive.google.com/file/d/16_t1Rkj5TccM0jbEwjcjWKUrbCjWvJVm/view?usp=drivesdk) `Imagens/computer-security/check-p1285.png`

<!-- PDF_PAGE: 1286 -->

# PDF p. 1286

## Review Questions

- 24.1 What is the basic building block of an 802.11 WLAN?
- 24.2 Define an extended service set.
- 24.3 List and briefly define IEEE 802.11 services.
- 24.4 Is a distribution system a wireless network?
- 24.5 How is the concept of an association related to that of mobility?
- 24.6 What security areas are addressed by IEEE 802.11i?
- 24.7 Briefly describe the four IEEE 802.11i phases of operation.
- 24.8 What is the difference between TKIP and CCMP?

<!-- PDF_PAGE: 1287 -->

# PDF p. 1287

## Problems

24.1 In IEEE 802.11, open system authentication simply consists of two communications. An authentication is requested by the client, which contains the station ID (typically the MAC address). This is followed by an authentication response from the AP/router containing a success or failure message. An example of when a failure may occur is if the client's MAC address is explicitly excluded in the AP/router configuration.

- a. What are the benefits of this authentication scheme?
- b. What are the security vulnerabilities of this authentication scheme?

24.2 Prior to the introduction of IEEE 802.11i, the security scheme for IEEE 802.11 was Wired Equivalent Privacy (WEP). WEP assumed all devices in the network share a secret key. The purpose of the authentication scenario is for the STA to prove that it possesses the secret key. Authentication proceeds as shown in Figure 24.13. The STA sends a message to the AP requesting authentication. The AP issues a challenge, which is a sequence of 128 random bytes sent as plaintext. The STA encrypts the challenge with the shared key and returns it to the AP. The AP decrypts the incoming value and compares it to the challenge that it sent. If there is a match, the AP confirms that authentication has succeeded.

- a. What are the benefits of this authentication scheme?
- b. This authentication scheme is incomplete. What is missing and why is this important? Hint : The addition of one or two messages would fix the problem.
- c. What is a cryptographic weakness of this scheme?

<!-- PDF_PAGE: 1288 -->

# PDF p. 1288

Figure 24.13 WEP Authentication



AP

The procedure involves a workstation and an access point (A P). Initially, the station sends a request for authentication to the A P. The A P then sends a challenge message containing a 128-bit random number to the station. The station responds with an encrypted version of the challenge number, and the A P decrypts the challenge response. If there is a match, the A P sends an authentication success message to the station.

24.3 For WEP, data integrity and data confidentiality are achieved using the RC4 stream encryption algorithm. The transmitter of an MPDU performs the following steps, referred to as encapsulation:

1. The transmitter selects an initial vector (IV) value.
2. The IV value is concatenated with the WEP key shared by transmitter and receiver to form the seed, or key input, to RC4.
3. A 32-bit cyclic redundancy check (CRC) is computed over all the bits of the MAC data field and appended to the data field. The CRC is a common error-detection code used in data link control protocols. In this case, the CRC serves as an integrity check value (ICV).

### Visual source notes

The review exercise illustrates a challenge-response exchange and the condition checked before successful authentication.

[Original PDF p. 1288 — asset-p1288-01 no Drive](https://drive.google.com/file/d/1cM0zXSLF7wwIBxr_bjZPRZ9GC4u-HYRi/view?usp=drivesdk) `Imagens/computer-security/asset-p1288-01.png` · [Original PDF p. 1288 — check-p1288 no Drive](https://drive.google.com/file/d/15vVwiQMObDyiDnJ3jyxsvi3VYsux5fGk/view?usp=drivesdk) `Imagens/computer-security/check-p1288.png`

<!-- PDF_PAGE: 1289 -->

# PDF p. 1289

4. The result of step 3 is encrypted using RC4 to form the ciphertext block.
5. The plaintext IV is prepended to the ciphertext block to form the encapsulated MPDU for transmission.
- a. Draw a block diagram that illustrates the encapsulation process.
- b. Describe the steps at the receiver end to recover the plaintext, and perform the integrity check.
- c. Draw a block diagram that illustrates part b.

24.4 A potential weakness of the CRC as an integrity check is that it is a linear function. This means that you can predict which bits of the CRC are changed if a single bit of the message is changed. Furthermore, it is possible to determine which combination of bits could be flipped in the message so the net result is no change in the CRC. Thus, there are a number of combinations of bit flippings of the plaintext message that leave the CRC unchanged, so message integrity is defeated. However, in WEP, if an attacker does not know the encryption key, the attacker does not have access to the plaintext, only to the ciphertext block. Does this mean that the ICV is protected from the bit flipping attack? Explain.
