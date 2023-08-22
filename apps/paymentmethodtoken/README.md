# An implementation of [Google Payment Method Token](https://developers.google.com/pay/api/payment-data-cryptography).

## Latest release

The most recent release is
<<<<<<< HEAD   (6c81de [Wextra-semi] Reland of suppress -Wextra-semi in tink)
[1.3.0](https://github.com/google/tink/releases/tag/v1.3.0), released
2020-03-11. API docs can be found
[here](https://google.github.com/tink/javadoc/apps-paymentmethodtoken/1.3.0).
=======
[1.4.0](https://github.com/google/tink/releases/tag/v1.4.0), released
2020-07-13. API docs can be found
[here](https://google.github.com/tink/javadoc/apps-paymentmethodtoken/1.4.0).
>>>>>>> BRANCH (a8ec74 Merge branch '1.4' of github.com:google/tink into 1.4)

The Maven group ID is `com.google.crypto.tink`, and the artifact ID is
`apps-paymentmethodtoken`.

To add a dependency using Maven:

```xml
<dependency>
  <groupId>com.google.crypto.tink</groupId>
  <artifactId>apps-paymentmethodtoken</artifactId>
<<<<<<< HEAD   (6c81de [Wextra-semi] Reland of suppress -Wextra-semi in tink)
  <version>1.3.0</version>
=======
  <version>1.4.0</version>
>>>>>>> BRANCH (a8ec74 Merge branch '1.4' of github.com:google/tink into 1.4)
</dependency>
```

## Snapshots

Snapshots of this app built from the master branch are available through Maven
using version `HEAD-SNAPSHOT`. API docs can be found
[here](https://google.github.com/tink/javadoc/apps-paymentmethodtoken/HEAD-SNAPSHOT).

To add a dependency using Maven:

```xml
<repositories>
<repository>
  <id>sonatype-snapshots</id>
  <name>sonatype-snapshots</name>
  <url>https://oss.sonatype.org/content/repositories/snapshots/</url>
  <snapshots>
    <enabled>true</enabled>
    <updatePolicy>always</updatePolicy>
  </snapshots>
  <releases>
    <updatePolicy>always</updatePolicy>
  </releases>
</repository>
</repositories>

<dependency>
  <groupId>com.google.crypto.tink</groupId>
  <artifactId>apps-paymentmethodtoken</artifactId>
  <version>HEAD-SNAPSHOT</version>
</dependency>
```
