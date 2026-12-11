// swift-tools-version: 5.8

// Q Matura – nagrywanie rozwiązań mówionych na iPadzie (PencilKit).
// Projekt aplikacji Swift Playgrounds: otwiera się w Swift Playgrounds (iPad, Mac) i w Xcode.

import PackageDescription
import AppleProductTypes

let package = Package(
    name: "Q Mowione",
    platforms: [
        .iOS("17.0")
    ],
    products: [
        .iOSApplication(
            name: "Q Mówione",
            targets: ["AppModule"],
            bundleIdentifier: "pl.quoz.mowione",
            displayVersion: "1.0",
            bundleVersion: "1",
            supportedDeviceFamilies: [
                .pad
            ],
            supportedInterfaceOrientations: [
                .portrait,
                .landscapeRight,
                .landscapeLeft,
                .portraitUpsideDown(.when(deviceFamilies: [.pad]))
            ],
            capabilities: [
                .microphone(purposeString: "Mikrofon nagrywa Twój głos do kolejnych kroków rozwiązania.")
            ]
        )
    ],
    targets: [
        .executableTarget(
            name: "AppModule",
            path: "."
        )
    ]
)
