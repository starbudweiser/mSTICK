import AppKit

/// Fenêtre « À propos » : modèle Socle (swift/AboutWindow.swift), mêmes mesures et même ordre.
@MainActor
enum About {
    private static var window: NSWindow?

    private static let sideMargin: CGFloat = 28
    private static let textWidth: CGFloat = 300

    static func show() {
        if window == nil { window = makeWindow() }
        window?.center()
        window?.present()
    }

    private static func label(_ text: String, size: CGFloat = 12, bold: Bool = false, secondary: Bool = false) -> NSTextField {
        let field = NSTextField(wrappingLabelWithString: text)
        field.font = Look.ns(size, bold: bold)
        field.textColor = secondary ? .secondaryLabelColor : .labelColor
        field.alignment = .center
        field.preferredMaxLayoutWidth = textWidth
        field.isSelectable = false
        field.translatesAutoresizingMaskIntoConstraints = false
        field.widthAnchor.constraint(lessThanOrEqualToConstant: textWidth).isActive = true
        return field
    }

    private static func brandedName() -> NSTextField {
        let field = label("mSTICK", size: 17, bold: true)
        let text = NSMutableAttributedString(attributedString: field.attributedStringValue)
        text.addAttribute(.foregroundColor, value: NSColor(red: 1.0, green: 0.80, blue: 0.22, alpha: 1), range: NSRange(location: 0, length: 1))
        field.attributedStringValue = text
        return field
    }

    /// Dernière ligne : « ♥ Soutenir le projet » (GitHub Sponsors), facultatif.
    private static func support() -> NSButton {
        let button = NSButton(title: "", target: LinkTarget.shared, action: #selector(LinkTarget.support))
        button.isBordered = false
        button.attributedTitle = NSAttributedString(string: "♥ " + L("about.support"), attributes: [
            .font: Look.ns(12), .foregroundColor: NSColor.labelColor, .underlineStyle: NSUnderlineStyle.single.rawValue])
        button.heightAnchor.constraint(greaterThanOrEqualToConstant: 28).isActive = true
        return button
    }

    /// Referme la fenêtre pour qu'elle soit refaite à la nouvelle police ou taille.
    static func reset() { window?.close(); window = nil }

    static func makeWindow() -> NSWindow {
        let info = Bundle.main.infoDictionary ?? [:]
        let version = info["CFBundleShortVersionString"] as? String ?? "?"
        let build = info["CFBundleVersion"] as? String ?? "?"

        let icon = NSImageView(image: NSApp.applicationIconImage)
        icon.imageScaling = .scaleProportionallyUpOrDown
        icon.translatesAutoresizingMaskIntoConstraints = false
        icon.widthAnchor.constraint(equalToConstant: 84).isActive = true
        icon.heightAnchor.constraint(equalToConstant: 84).isActive = true

        let views: [NSView] = [
            icon,
            brandedName(),
            label(L("about.version", version, build), secondary: true),
            label(L("about.tagline")),
            label("Starbudweiser & Claude Code (Anthropic)", bold: true),
            label(L("about.collection"), secondary: true),
            label(L("about.license")),
            label(L("about.disclaimer"), secondary: true),
            label(L("about.credit"), secondary: true),
            support(),
        ]
        let stack = NSStackView(views: views)
        stack.orientation = .vertical
        stack.alignment = .centerX
        stack.spacing = 12
        stack.setCustomSpacing(6, after: views[1])
        stack.setCustomSpacing(18, after: views[2])
        stack.edgeInsets = NSEdgeInsets(top: 28, left: sideMargin, bottom: 28, right: sideMargin)
        stack.translatesAutoresizingMaskIntoConstraints = false
        // Largeur fixée : le texte garde ses marges de chaque côté quelle que soit la langue.
        stack.widthAnchor.constraint(equalToConstant: textWidth + 2 * sideMargin).isActive = true

        let window = NSWindow(contentRect: .zero, styleMask: [.titled, .closable], backing: .buffered, defer: false)
        window.title = L("about.menu")
        window.isReleasedWhenClosed = false
        let content = NSView()
        content.addSubview(stack)
        NSLayoutConstraint.activate([
            stack.topAnchor.constraint(equalTo: content.topAnchor),
            stack.leadingAnchor.constraint(equalTo: content.leadingAnchor),
            stack.trailingAnchor.constraint(equalTo: content.trailingAnchor),
            stack.bottomAnchor.constraint(equalTo: content.bottomAnchor),
        ])
        content.layoutSubtreeIfNeeded()
        content.layoutSubtreeIfNeeded() // les textes à la ligne ne connaissent leur hauteur qu'après une première passe
        let natural = content.fittingSize
        content.frame.size = natural
        let zoomed = ZoomView(content, zoom: 1)
        zoomed.zoom = Look.zoom
        zoomed.frame.size = NSSize(width: natural.width * Look.zoom, height: natural.height * Look.zoom)
        window.contentView = zoomed
        window.setContentSize(zoomed.frame.size)
        return window
    }
}

private final class LinkTarget: NSObject {
    @MainActor static let shared = LinkTarget()
    @objc func support() { NSWorkspace.shared.open(URL(string: "https://github.com/sponsors/starbudweiser")!) }
}
