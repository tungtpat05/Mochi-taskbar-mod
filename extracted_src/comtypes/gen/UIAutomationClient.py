from enum import IntFlag

import comtypes.gen._944DE083_8FB8_45CF_BCB7_C477ACB2F897_0_1_0 as __wrapper_module__
from comtypes.gen._944DE083_8FB8_45CF_BCB7_C477ACB2F897_0_1_0 import (
    IUIAutomationProxyFactory, IUIAutomation2,
    UIA_FontWeightAttributeId, ProviderOptions_ClientSideProvider,
    UIA_SelectionPattern2Id, IUIAutomationElement5,
    UIA_TextEditPatternId, UIA_AfterParagraphSpacingAttributeId,
    IUIAutomationObjectModelPattern, TreeScope_Descendants,
    ExpandCollapseState_Expanded, UIA_LiveRegionChangedEventId,
    IUIAutomationMultipleViewPattern, UIA_DockPatternId,
    WindowInteractionState_Running,
    AnnotationType_EditingLockedChange,
    UIA_TableItemColumnHeaderItemsPropertyId, UIA_MenuOpenedEventId,
    AnnotationType_SpellingError, WindowInteractionState_Closing,
    UIA_AutomationPropertyChangedEventId, UIA_TabItemControlTypeId,
    UIA_ClickablePointPropertyId, RowOrColumnMajor_ColumnMajor,
    UIA_InvokePatternId, GUID, UIA_Window_WindowClosedEventId,
    ConnectionRecoveryBehaviorOptions_Disabled,
    CoalesceEventsOptions_Disabled, AnnotationType_InsertionChange,
    UIA_ExpandCollapseExpandCollapseStatePropertyId,
    UIA_MarginBottomAttributeId,
    UIA_SelectionIsSelectionRequiredPropertyId,
    UIA_ScrollVerticalViewSizePropertyId,
    UIA_IsDropTargetPatternAvailablePropertyId,
    WindowInteractionState_ReadyForUserInteraction,
    UIA_IsTextEditPatternAvailablePropertyId, UIA_SizePropertyId,
    UIA_AnnotationAnnotationTypeNamePropertyId,
    WindowVisualState_Maximized, UIA_DragPatternId,
    UIA_StyleIdAttributeId, UIA_DragDropEffectPropertyId,
    UIA_IsRangeValuePatternAvailablePropertyId,
    UIA_BeforeParagraphSpacingAttributeId,
    UIA_ProgressBarControlTypeId, UIA_SelectionPatternId,
    IUIAutomationStructureChangedEventHandler,
    UIA_LegacyIAccessibleDefaultActionPropertyId,
    UIA_IsTogglePatternAvailablePropertyId, IUIAutomationElement2,
    UIA_MultipleViewCurrentViewPropertyId,
    UIA_IsTextChildPatternAvailablePropertyId,
    UIA_MenuModeStartEventId, StyleId_Heading1,
    ProviderOptions_HasNativeIAccessible, UiaChangeInfo,
    UIA_InputReachedTargetEventId, UIA_IsSubscriptAttributeId,
    UIA_OutlineThicknessPropertyId,
    UIA_LegacyIAccessibleNamePropertyId,
    UIA_BackgroundColorAttributeId,
    UIA_IsSelectionPattern2AvailablePropertyId,
    UIA_ActiveTextPositionChangedEventId,
    UIA_DropTarget_DragLeaveEventId, UIA_OrientationPropertyId,
    typelib_path, UIA_DragIsGrabbedPropertyId,
    UIA_WindowWindowVisualStatePropertyId, OrientationType_None,
    AutomationElementMode_None, UIA_ControlTypePropertyId,
    UIA_TableItemPatternId, UIA_LocalizedLandmarkTypePropertyId,
    UIA_SearchLandmarkTypeId, IUIAutomationInvokePattern,
    UIA_Transform2ZoomMaximumPropertyId, UIA_FlowsFromPropertyId,
    ZoomUnit_SmallDecrement, UIA_LinkAttributeId, HeadingLevel4,
    UIA_Window_WindowOpenedEventId,
    NotificationProcessing_ImportantAll,
    UIA_FullDescriptionPropertyId, ScrollAmount_NoAmount,
    StyleId_Heading2, IUIAutomationTablePattern,
    UIA_RuntimeIdPropertyId, UIA_TransformCanRotatePropertyId,
    TextUnit_Paragraph, IUIAutomationDragPattern,
    UIA_RangeValuePatternId, BSTR, IUIAutomationBoolCondition,
    UIA_StylesFillPatternStylePropertyId, UIA_CulturePropertyId,
    NavigateDirection_NextSibling, UIA_WindowPatternId,
    UIA_SayAsInterpretAsAttributeId, UIA_AsyncContentLoadedEventId,
    UIA_IsSelectionItemPatternAvailablePropertyId, StyleId_Heading8,
    ZoomUnit_SmallIncrement, UIA_NativeWindowHandlePropertyId,
    UIA_CustomLandmarkTypeId, UIA_OutlineColorPropertyId,
    StyleId_Subtitle, UIA_HeadingLevelPropertyId,
    AnnotationType_Unknown, UIA_UnderlineStyleAttributeId,
    AnnotationType_FormulaError, IUIAutomationChangesEventHandler,
    UIA_SplitButtonControlTypeId, HeadingLevel8,
    ProviderOptions_RefuseNonClientSupport, UIA_MarginTopAttributeId,
    SynchronizedInputType_KeyDown, UIA_ExpandCollapsePatternId,
    UIA_CapStyleAttributeId, UIA_CustomControlTypeId,
    IUIAutomationTextEditPattern,
    UIA_StylesExtendedPropertiesPropertyId,
    UIA_LegacyIAccessiblePatternId, UIA_GridItemColumnSpanPropertyId,
    UIA_LegacyIAccessibleKeyboardShortcutPropertyId,
    UIA_LegacyIAccessibleValuePropertyId,
    UIA_IsSpreadsheetItemPatternAvailablePropertyId,
    NavigateDirection_LastChild, UIA_IsItalicAttributeId,
    DockPosition_Top, UIA_AnnotationObjectsPropertyId,
    OrientationType_Horizontal,
    UIA_HostedFragmentRootsInvalidatedEventId,
    UIA_AnnotationTargetPropertyId,
    UIA_RangeValueLargeChangePropertyId,
    UIA_Selection2LastSelectedItemPropertyId,
    UIA_CheckBoxControlTypeId,
    StructureChangeType_ChildrenInvalidated,
    UIA_BoundingRectanglePropertyId, AnnotationType_Footnote,
    IUIAutomationStylesPattern, UIA_DockDockPositionPropertyId,
    Assertive, SynchronizedInputType_LeftMouseDown, IUIAutomation,
    UIA_VirtualizedItemPatternId, TextPatternRangeEndpoint_End,
    UIA_GridItemPatternId, UIA_LegacyIAccessibleStatePropertyId,
    UIA_AnnotationTypesAttributeId, TreeScope_Parent, StyleId_Title,
    ExpandCollapseState_Collapsed, UIA_GroupControlTypeId,
    UIA_DropTarget_DragEnterEventId, COMMETHOD,
    NotificationProcessing_CurrentThenMostRecent,
    UIA_StrikethroughStyleAttributeId, IUIAutomationTextPattern2,
    UIA_LocalizedControlTypePropertyId, NotificationProcessing_All,
    UIA_LineSpacingAttributeId, DockPosition_Fill,
    UIA_ToolTipOpenedEventId, UIA_Text_TextSelectionChangedEventId,
    UIA_TextPatternId, TextUnit_Page, dispid,
    UIA_IsCustomNavigationPatternAvailablePropertyId,
    NavigateDirection_PreviousSibling, AnnotationType_Footer, Library,
    UIA_IsHiddenAttributeId, UIA_MenuModeEndEventId,
    SynchronizedInputType_LeftMouseUp,
    UIA_IsTableItemPatternAvailablePropertyId,
    IUIAutomationActiveTextPositionChangedEventHandler,
    IUIAutomationLegacyIAccessiblePattern, ToggleState_Off,
    UIA_TransformPattern2Id, IUIAutomation5, HRESULT,
    StyleId_Heading4, TextUnit_Format, UIA_Text_TextChangedEventId,
    StyleId_Heading7, UIA_ProcessIdPropertyId,
    ProviderOptions_NonClientAreaProvider,
    UIA_IsSpreadsheetPatternAvailablePropertyId, TextUnit_Line,
    UIA_LegacyIAccessibleSelectionPropertyId,
    UIA_LegacyIAccessibleRolePropertyId, UIA_CalendarControlTypeId,
    ProviderOptions_ProviderOwnsSetFocus, AnnotationType_Sensitive,
    UIA_SpreadsheetPatternId, ScrollAmount_SmallIncrement,
    HeadingLevel1, UIA_IsTransformPatternAvailablePropertyId,
    UIA_TitleBarControlTypeId, ProviderOptions_UseClientCoordinates,
    IDispatch, UIA_IsPasswordPropertyId,
    AnnotationType_DeletionChange, WindowVisualState_Minimized,
    UIA_SayAsInterpretAsMetadataId,
    UIA_Transform2ZoomMinimumPropertyId, UIA_Invoke_InvokedEventId,
    UIA_HyperlinkControlTypeId, IUIAutomationSpreadsheetPattern,
    UIA_MenuBarControlTypeId, IUIAutomationProxyFactoryMapping,
    UIA_StatusBarControlTypeId, TextEditChangeType_None, WSTRING,
    UIA_ScrollVerticalScrollPercentPropertyId,
    UIA_IsObjectModelPatternAvailablePropertyId, HeadingLevel5,
    UIA_IsExpandCollapsePatternAvailablePropertyId,
    IUIAutomationTextChildPattern, UIA_SliderControlTypeId,
    UIA_IsReadOnlyAttributeId, UIA_VisualEffectsPropertyId,
    UIA_WindowCanMaximizePropertyId, tagPOINT,
    IUIAutomationGridPattern,
    UIA_IsAnnotationPatternAvailablePropertyId,
    UIA_ComboBoxControlTypeId, UIA_SelectionItemIsSelectedPropertyId,
    NotificationProcessing_ImportantCurrentThenMostRecent,
    UIA_CaretBidiModeAttributeId, UIA_StrikethroughColorAttributeId,
    UIA_DragDropEffectsPropertyId, UIA_ToolBarControlTypeId,
    UIA_TransformPatternId, UIA_ItemTypePropertyId,
    ProviderOptions_ServerSideProvider,
    UIA_TableRowOrColumnMajorPropertyId, UIA_ListControlTypeId,
    IUIAutomationSynchronizedInputPattern, UIA_IsEnabledPropertyId,
    _check_version, UIA_TreeControlTypeId,
    UIA_IsSuperscriptAttributeId, UIA_ItemContainerPatternId,
    UIA_SpreadsheetItemAnnotationObjectsPropertyId,
    UIA_IsRequiredForFormPropertyId, UIA_TabsAttributeId,
    UIA_LabeledByPropertyId, StyleId_Heading9,
    UIA_IsPeripheralPropertyId, UIA_TransformCanResizePropertyId,
    PropertyConditionFlags_MatchSubstring,
    UIA_SelectionSelectionPropertyId,
    UIA_ScrollVerticallyScrollablePropertyId, HeadingLevel6,
    OrientationType_Vertical, DockPosition_Bottom,
    UIA_ItemStatusPropertyId, UIA_GridItemColumnPropertyId,
    UIA_ValueIsReadOnlyPropertyId,
    UIA_IsScrollPatternAvailablePropertyId,
    UIA_ScrollHorizontalViewSizePropertyId, StyleId_Normal,
    IUIAutomationScrollItemPattern, UIA_BulletStyleAttributeId,
    UIA_ProviderDescriptionPropertyId,
    UIA_IsKeyboardFocusablePropertyId, UIA_SynchronizedInputPatternId,
    UIA_AcceleratorKeyPropertyId, UIA_CaretPositionAttributeId,
    UIA_FillColorPropertyId, UIA_TableItemRowHeaderItemsPropertyId,
    UIA_IsDataValidForFormPropertyId,
    StructureChangeType_ChildrenReordered,
    UIA_Selection_InvalidatedEventId, NavigateDirection_Parent,
    UIA_ToolTipClosedEventId, IUIAutomationSelectionItemPattern,
    StyleId_BulletedList, UIA_IsOffscreenPropertyId,
    UIA_LegacyIAccessibleHelpPropertyId, UIA_ValuePatternId,
    ZoomUnit_NoAmount, UIA_AnnotationAnnotationTypeIdPropertyId,
    UIA_AnnotationTypesPropertyId,
    UIA_SelectionItem_ElementAddedToSelectionEventId,
    UIA_IsLegacyIAccessiblePatternAvailablePropertyId,
    IUIAutomationRangeValuePattern, UIA_IsContentElementPropertyId,
    UIA_SelectionItem_ElementRemovedFromSelectionEventId,
    UIA_RangeValueValuePropertyId,
    UIA_DropTargetDropTargetEffectPropertyId,
    IUIAutomationValuePattern, NotificationKind_Other,
    TextEditChangeType_CompositionFinalized,
    StructureChangeType_ChildAdded, _lcid,
    UIA_HeaderItemControlTypeId, AnnotationType_ConflictingChange,
    IUIAutomationSelectionPattern,
    UIA_SpreadsheetItemFormulaPropertyId, ZoomUnit_LargeIncrement,
    UIA_IsDragPatternAvailablePropertyId,
    UIA_IsInvokePatternAvailablePropertyId, IUIAutomation4,
    UIA_FlowsToPropertyId,
    UIA_IsMultipleViewPatternAvailablePropertyId,
    UIA_AnnotationPatternId, UIA_HelpTextPropertyId,
    RowOrColumnMajor_RowMajor, PropertyConditionFlags_IgnoreCase,
    UIA_DropTargetPatternId, HeadingLevel9,
    IUIAutomationTransformPattern, UIA_TextFlowDirectionsAttributeId,
    TreeScope_Ancestors, IUIAutomationCondition,
    AnnotationType_Mathematics, UIA_GridColumnCountPropertyId,
    NotificationKind_ItemRemoved, IUIAutomationElementArray,
    UIA_ScrollPatternId, UIA_Selection2CurrentSelectedItemPropertyId,
    IUIAutomationWindowPattern, UIA_ButtonControlTypeId,
    _midlSAFEARRAY, UIA_AppBarControlTypeId,
    IUIAutomationTextRangeArray, UIA_FontNameAttributeId,
    UIA_DescribedByPropertyId, IUnknown,
    UIA_IsControlElementPropertyId,
    IUIAutomationSpreadsheetItemPattern,
    SynchronizedInputType_RightMouseUp,
    IUIAutomationCustomNavigationPattern,
    IUIAutomationPropertyChangedEventHandler,
    AnnotationType_ExternalChange, UIA_NamePropertyId,
    UIA_EditControlTypeId, IUIAutomationElement, StyleId_Heading6,
    UIA_Drag_DragStartEventId, UIA_DropTarget_DroppedEventId,
    UIA_SemanticZoomControlTypeId, RowOrColumnMajor_Indeterminate,
    UIA_TableRowHeadersPropertyId, TreeTraversalOptions_PostOrder,
    UIA_TablePatternId, UIA_RangeValueSmallChangePropertyId,
    UIA_LandmarkTypePropertyId, UIA_RangeValueIsReadOnlyPropertyId,
    UIA_GridItemContainingGridPropertyId, IUIAutomationElement6,
    UIA_WindowCanMinimizePropertyId, TextEditChangeType_AutoComplete,
    NotificationProcessing_ImportantMostRecent,
    UIA_InputDiscardedEventId, UIA_IsValuePatternAvailablePropertyId,
    UIA_ThumbControlTypeId, IRawElementProviderSimple,
    UIA_SelectionItemPatternId, UIA_ImageControlTypeId,
    UIA_PaneControlTypeId, UIA_MultipleViewSupportedViewsPropertyId,
    UIA_SelectionCanSelectMultiplePropertyId,
    ProviderOptions_OverrideProvider,
    TreeTraversalOptions_LastToFirstOrder, IUIAutomationTextRange2,
    IUIAutomationSelectionPattern2, IUIAutomationOrCondition,
    TreeTraversalOptions_Default, UIA_GridRowCountPropertyId,
    UIA_IsStylesPatternAvailablePropertyId, UIA_IsActiveAttributeId,
    UIA_ScrollHorizontalScrollPercentPropertyId,
    StructureChangeType_ChildRemoved, UIA_DocumentControlTypeId,
    StructureChangeType_ChildrenBulkAdded, HeadingLevel_None,
    IUIAutomationProxyFactoryEntry, StyleId_Emphasis,
    UIA_AccessKeyPropertyId, UIA_StructureChangedEventId,
    IUIAutomationTextRange3, TreeScope_Subtree,
    TextPatternRangeEndpoint_Start, UIA_RangeValueMinimumPropertyId,
    IUIAutomationTreeWalker, UIA_SpinnerControlTypeId,
    UIA_IsGridPatternAvailablePropertyId, UIA_LevelPropertyId,
    AnnotationType_TrackChanges, UIA_ObjectModelPatternId,
    SupportedTextSelection_None, AutomationElementMode_Full,
    UIA_ToggleToggleStatePropertyId, UIA_MenuClosedEventId,
    ProviderOptions_UseComThreading,
    IUIAutomationItemContainerPattern, UIA_SystemAlertEventId,
    UIA_FormLandmarkTypeId, IUIAutomationTransformPattern2,
    UIA_DragGrabbedItemsPropertyId, UIA_AnimationStyleAttributeId,
    AnnotationType_UnsyncedChange, UIA_CultureAttributeId,
    UIA_WindowWindowInteractionStatePropertyId,
    IUIAutomationTextPattern, UIA_AriaRolePropertyId,
    PropertyConditionFlags_None,
    IUIAutomationFocusChangedEventHandler,
    UIA_LegacyIAccessibleDescriptionPropertyId,
    UIA_FontSizeAttributeId, UIA_DataGridControlTypeId,
    UIA_StylesStyleIdPropertyId, UIA_Selection2ItemCountPropertyId,
    UIA_IsDockPatternAvailablePropertyId, StyleId_NumberedList,
    IUIAutomationElement3, UIA_IsWindowPatternAvailablePropertyId,
    IUIAutomationPropertyCondition,
    UIA_IsScrollItemPatternAvailablePropertyId,
    NotificationKind_ActionCompleted, UIA_ValueValuePropertyId,
    UIA_IsTransformPattern2AvailablePropertyId,
    UIA_ScrollBarControlTypeId, DockPosition_None, StyleId_Heading3,
    UIA_MarginTrailingAttributeId, UIA_LayoutInvalidatedEventId,
    UIA_IsTablePatternAvailablePropertyId,
    UIA_IndentationTrailingAttributeId, AnnotationType_Endnote,
    UIA_DataItemControlTypeId,
    IUIAutomationTextEditTextChangedEventHandler,
    ZoomUnit_LargeDecrement, Off,
    UIA_SpreadsheetItemAnnotationTypesPropertyId,
    UIA_ToolTipControlTypeId, UIA_RangeValueMaximumPropertyId,
    UIA_SelectionItemSelectionContainerPropertyId,
    UIA_IndentationFirstLineAttributeId, UIA_LiveSettingPropertyId,
    UIA_HasKeyboardFocusPropertyId, UIA_MenuControlTypeId,
    IUIAutomationTogglePattern, UIA_PositionInSetPropertyId,
    UIA_AnnotationDateTimePropertyId, UIA_CustomNavigationPatternId,
    UIA_Drag_DragCancelEventId, SupportedTextSelection_Single,
    IUIAutomationVirtualizedItemPattern,
    UIA_WindowIsTopmostPropertyId, UIA_OverlineColorAttributeId,
    IUIAutomationTextRange, NotificationKind_ItemAdded,
    NavigateDirection_FirstChild, UIA_NavigationLandmarkTypeId,
    SynchronizedInputType_RightMouseDown, UIA_ScrollItemPatternId,
    IUIAutomationEventHandlerGroup,
    UIA_DropTargetDropTargetEffectsPropertyId,
    UIA_Transform2CanZoomPropertyId, CoClass,
    WindowInteractionState_BlockedByModalWindow, UIA_StylesPatternId,
    UIA_TogglePatternId, IUIAutomationAndCondition,
    UIA_IsSelectionPatternAvailablePropertyId, IUIAutomation6,
    NotificationKind_ActionAborted, DockPosition_Left,
    UIA_TableColumnHeadersPropertyId, IUIAutomationEventHandler,
    IUIAutomationElement9, StructureChangeType_ChildrenBulkRemoved,
    UIA_IsGridItemPatternAvailablePropertyId,
    UIA_FrameworkIdPropertyId, HeadingLevel7,
    UIA_StylesShapePropertyId,
    UIA_IsVirtualizedItemPatternAvailablePropertyId,
    IUIAutomationNotCondition, TextUnit_Document, IUIAutomation3,
    UIA_GridItemRowSpanPropertyId,
    IUIAutomationNotificationEventHandler,
    UIA_AriaPropertiesPropertyId, UIA_FillTypePropertyId,
    UIA_WindowControlTypeId, UIA_SelectionItem_ElementSelectedEventId,
    SupportedTextSelection_Multiple, IUIAutomationElement7,
    UIA_TransformCanMovePropertyId, ToggleState_On,
    TextEditChangeType_Composition, UIA_TextControlTypeId,
    UIA_SeparatorControlTypeId, UIA_IndentationLeadingAttributeId,
    UIA_IsTextPattern2AvailablePropertyId, UIA_CenterPointPropertyId,
    AnnotationType_DataValidationError, UIA_SpreadsheetItemPatternId,
    UIA_TextEdit_ConversionTargetChangedEventId,
    UIA_IsSynchronizedInputPatternAvailablePropertyId, tagRECT,
    UIA_AutomationIdPropertyId, CUIAutomation,
    SynchronizedInputType_KeyUp, UIA_IsTextPatternAvailablePropertyId,
    UIA_ScrollHorizontallyScrollablePropertyId,
    UIA_InputReachedOtherElementEventId,
    IUIAutomationTableItemPattern, TreeScope_None,
    IUIAutomationAnnotationPattern, UIA_TableControlTypeId,
    TextUnit_Word, StyleId_Quote, ExpandCollapseState_LeafNode,
    AnnotationType_Highlighted, StyleId_Custom,
    UIA_MainLandmarkTypeId, ScrollAmount_LargeIncrement,
    UIA_ControllerForPropertyId, UIA_HeaderControlTypeId,
    UIA_OptimizeForVisualContentPropertyId,
    IUIAutomationGridItemPattern, UIA_OutlineStylesAttributeId,
    TreeScope_Children, UIA_StylesFillColorPropertyId,
    ScrollAmount_LargeDecrement, UIA_ForegroundColorAttributeId,
    UIA_MarginLeadingAttributeId, UIA_SelectionActiveEndAttributeId,
    ExtendedProperty, AnnotationType_AdvancedProofingIssue,
    TextEditChangeType_AutoCorrect, TreeScope_Element,
    UIA_UnderlineColorAttributeId, UIA_AnnotationAuthorPropertyId,
    ConnectionRecoveryBehaviorOptions_Enabled, IAccessible,
    UIA_StylesStyleNamePropertyId, UIA_AnnotationObjectsAttributeId,
    UIA_TextChildPatternId, IUIAutomationScrollPattern,
    UIA_StyleNameAttributeId, AnnotationType_Header, StyleId_Heading5,
    UIA_GridItemRowPropertyId, UIA_SummaryChangeId,
    UIA_OverlineStyleAttributeId, UIA_RadioButtonControlTypeId,
    UIA_TreeItemControlTypeId, UIA_Transform2ZoomLevelPropertyId,
    CoalesceEventsOptions_Enabled, Polite, UIA_SizeOfSetPropertyId,
    IUIAutomationExpandCollapsePattern, AnnotationType_GrammarError,
    UIA_ClassNamePropertyId, UIA_TextEdit_TextChangedEventId, VARIANT,
    UIA_TabControlTypeId, UIA_GridPatternId,
    AnnotationType_FormatChange,
    AnnotationType_CircularReferenceError,
    UIA_AutomationFocusChangedEventId, HeadingLevel2,
    IUIAutomationElement4, UIA_TextPattern2Id,
    WindowVisualState_Normal, UIA_IsDialogPropertyId,
    UIA_Selection2FirstSelectedItemPropertyId, DockPosition_Right,
    CUIAutomation8, UIA_ListItemControlTypeId, AnnotationType_Author,
    IUIAutomationCacheRequest, ExpandCollapseState_PartiallyExpanded,
    UIA_ChangesEventId, WindowInteractionState_NotResponding,
    UIA_MultipleViewPatternId, AnnotationType_Comment,
    AnnotationType_MoveChange, IUIAutomationElement8,
    UIA_LegacyIAccessibleChildIdPropertyId, ToggleState_Indeterminate,
    UIA_WindowIsModalPropertyId,
    UIA_IsItemContainerPatternAvailablePropertyId,
    UIA_Drag_DragCompleteEventId, TextUnit_Character, HeadingLevel3,
    UIA_StylesFillPatternColorPropertyId, UIA_NotificationEventId,
    UIA_RotationPropertyId, ScrollAmount_SmallDecrement,
    UIA_HorizontalTextAlignmentAttributeId,
    IUIAutomationDropTargetPattern, IUIAutomationDockPattern,
    UIA_MenuItemControlTypeId, NotificationProcessing_MostRecent
)


class DockPosition(IntFlag):
    DockPosition_Top = 0
    DockPosition_Left = 1
    DockPosition_Bottom = 2
    DockPosition_Right = 3
    DockPosition_Fill = 4
    DockPosition_None = 5


class PropertyConditionFlags(IntFlag):
    PropertyConditionFlags_None = 0
    PropertyConditionFlags_IgnoreCase = 1
    PropertyConditionFlags_MatchSubstring = 2


class TextEditChangeType(IntFlag):
    TextEditChangeType_None = 0
    TextEditChangeType_AutoCorrect = 1
    TextEditChangeType_Composition = 2
    TextEditChangeType_CompositionFinalized = 3
    TextEditChangeType_AutoComplete = 4


class ExpandCollapseState(IntFlag):
    ExpandCollapseState_Collapsed = 0
    ExpandCollapseState_Expanded = 1
    ExpandCollapseState_PartiallyExpanded = 2
    ExpandCollapseState_LeafNode = 3


class StructureChangeType(IntFlag):
    StructureChangeType_ChildAdded = 0
    StructureChangeType_ChildRemoved = 1
    StructureChangeType_ChildrenInvalidated = 2
    StructureChangeType_ChildrenBulkAdded = 3
    StructureChangeType_ChildrenBulkRemoved = 4
    StructureChangeType_ChildrenReordered = 5


class TreeScope(IntFlag):
    TreeScope_None = 0
    TreeScope_Element = 1
    TreeScope_Children = 2
    TreeScope_Descendants = 4
    TreeScope_Parent = 8
    TreeScope_Ancestors = 16
    TreeScope_Subtree = 7


class SynchronizedInputType(IntFlag):
    SynchronizedInputType_KeyUp = 1
    SynchronizedInputType_KeyDown = 2
    SynchronizedInputType_LeftMouseUp = 4
    SynchronizedInputType_LeftMouseDown = 8
    SynchronizedInputType_RightMouseUp = 16
    SynchronizedInputType_RightMouseDown = 32


class TextPatternRangeEndpoint(IntFlag):
    TextPatternRangeEndpoint_Start = 0
    TextPatternRangeEndpoint_End = 1


class TextUnit(IntFlag):
    TextUnit_Character = 0
    TextUnit_Format = 1
    TextUnit_Word = 2
    TextUnit_Line = 3
    TextUnit_Paragraph = 4
    TextUnit_Page = 5
    TextUnit_Document = 6


class AutomationElementMode(IntFlag):
    AutomationElementMode_None = 0
    AutomationElementMode_Full = 1


class ScrollAmount(IntFlag):
    ScrollAmount_LargeDecrement = 0
    ScrollAmount_SmallDecrement = 1
    ScrollAmount_NoAmount = 2
    ScrollAmount_LargeIncrement = 3
    ScrollAmount_SmallIncrement = 4


class WindowVisualState(IntFlag):
    WindowVisualState_Normal = 0
    WindowVisualState_Maximized = 1
    WindowVisualState_Minimized = 2


class WindowInteractionState(IntFlag):
    WindowInteractionState_Running = 0
    WindowInteractionState_Closing = 1
    WindowInteractionState_ReadyForUserInteraction = 2
    WindowInteractionState_BlockedByModalWindow = 3
    WindowInteractionState_NotResponding = 4


class SupportedTextSelection(IntFlag):
    SupportedTextSelection_None = 0
    SupportedTextSelection_Single = 1
    SupportedTextSelection_Multiple = 2


class ToggleState(IntFlag):
    ToggleState_Off = 0
    ToggleState_On = 1
    ToggleState_Indeterminate = 2


class NotificationKind(IntFlag):
    NotificationKind_ItemAdded = 0
    NotificationKind_ItemRemoved = 1
    NotificationKind_ActionCompleted = 2
    NotificationKind_ActionAborted = 3
    NotificationKind_Other = 4


class RowOrColumnMajor(IntFlag):
    RowOrColumnMajor_RowMajor = 0
    RowOrColumnMajor_ColumnMajor = 1
    RowOrColumnMajor_Indeterminate = 2


class NotificationProcessing(IntFlag):
    NotificationProcessing_ImportantAll = 0
    NotificationProcessing_ImportantMostRecent = 1
    NotificationProcessing_All = 2
    NotificationProcessing_MostRecent = 3
    NotificationProcessing_CurrentThenMostRecent = 4
    NotificationProcessing_ImportantCurrentThenMostRecent = 5


class ZoomUnit(IntFlag):
    ZoomUnit_NoAmount = 0
    ZoomUnit_LargeDecrement = 1
    ZoomUnit_SmallDecrement = 2
    ZoomUnit_LargeIncrement = 3
    ZoomUnit_SmallIncrement = 4


class NavigateDirection(IntFlag):
    NavigateDirection_Parent = 0
    NavigateDirection_NextSibling = 1
    NavigateDirection_PreviousSibling = 2
    NavigateDirection_FirstChild = 3
    NavigateDirection_LastChild = 4


class ConnectionRecoveryBehaviorOptions(IntFlag):
    ConnectionRecoveryBehaviorOptions_Disabled = 0
    ConnectionRecoveryBehaviorOptions_Enabled = 1


class CoalesceEventsOptions(IntFlag):
    CoalesceEventsOptions_Disabled = 0
    CoalesceEventsOptions_Enabled = 1


class OrientationType(IntFlag):
    OrientationType_None = 0
    OrientationType_Horizontal = 1
    OrientationType_Vertical = 2


class LiveSetting(IntFlag):
    Off = 0
    Polite = 1
    Assertive = 2


class TreeTraversalOptions(IntFlag):
    TreeTraversalOptions_Default = 0
    TreeTraversalOptions_PostOrder = 1
    TreeTraversalOptions_LastToFirstOrder = 2


class ProviderOptions(IntFlag):
    ProviderOptions_ClientSideProvider = 1
    ProviderOptions_ServerSideProvider = 2
    ProviderOptions_NonClientAreaProvider = 4
    ProviderOptions_OverrideProvider = 8
    ProviderOptions_ProviderOwnsSetFocus = 16
    ProviderOptions_UseComThreading = 32
    ProviderOptions_RefuseNonClientSupport = 64
    ProviderOptions_HasNativeIAccessible = 128
    ProviderOptions_UseClientCoordinates = 256


__all__ = [
    'IUIAutomationProxyFactory', 'IUIAutomation2',
    'UIA_FontWeightAttributeId', 'ProviderOptions_ClientSideProvider',
    'UIA_SelectionPattern2Id', 'IUIAutomationElement5',
    'UIA_TextEditPatternId', 'UIA_AfterParagraphSpacingAttributeId',
    'IUIAutomationObjectModelPattern', 'TreeScope_Descendants',
    'ExpandCollapseState_Expanded', 'UIA_LiveRegionChangedEventId',
    'IUIAutomationMultipleViewPattern', 'UIA_DockPatternId',
    'WindowInteractionState_Running',
    'AnnotationType_EditingLockedChange',
    'UIA_TableItemColumnHeaderItemsPropertyId',
    'UIA_MenuOpenedEventId', 'AnnotationType_SpellingError',
    'WindowInteractionState_Closing',
    'UIA_AutomationPropertyChangedEventId',
    'UIA_TabItemControlTypeId', 'UIA_ClickablePointPropertyId',
    'RowOrColumnMajor_ColumnMajor', 'UIA_InvokePatternId',
    'DockPosition', 'UIA_Window_WindowClosedEventId',
    'ConnectionRecoveryBehaviorOptions_Disabled',
    'CoalesceEventsOptions_Disabled',
    'AnnotationType_InsertionChange',
    'UIA_ExpandCollapseExpandCollapseStatePropertyId',
    'UIA_MarginBottomAttributeId',
    'UIA_SelectionIsSelectionRequiredPropertyId',
    'UIA_ScrollVerticalViewSizePropertyId',
    'UIA_IsDropTargetPatternAvailablePropertyId',
    'WindowInteractionState_ReadyForUserInteraction',
    'UIA_IsTextEditPatternAvailablePropertyId', 'UIA_SizePropertyId',
    'UIA_AnnotationAnnotationTypeNamePropertyId',
    'WindowVisualState_Maximized', 'UIA_DragPatternId',
    'UIA_StyleIdAttributeId', 'UIA_DragDropEffectPropertyId',
    'UIA_IsRangeValuePatternAvailablePropertyId',
    'UIA_BeforeParagraphSpacingAttributeId',
    'UIA_ProgressBarControlTypeId', 'UIA_SelectionPatternId',
    'SupportedTextSelection',
    'IUIAutomationStructureChangedEventHandler',
    'UIA_LegacyIAccessibleDefaultActionPropertyId',
    'UIA_IsTogglePatternAvailablePropertyId', 'IUIAutomationElement2',
    'UIA_MultipleViewCurrentViewPropertyId', 'AutomationElementMode',
    'UIA_IsTextChildPatternAvailablePropertyId',
    'UIA_MenuModeStartEventId', 'StyleId_Heading1',
    'ProviderOptions_HasNativeIAccessible', 'UiaChangeInfo',
    'UIA_InputReachedTargetEventId', 'UIA_IsSubscriptAttributeId',
    'UIA_OutlineThicknessPropertyId',
    'UIA_LegacyIAccessibleNamePropertyId',
    'UIA_BackgroundColorAttributeId',
    'UIA_IsSelectionPattern2AvailablePropertyId',
    'UIA_ActiveTextPositionChangedEventId',
    'UIA_DropTarget_DragLeaveEventId', 'UIA_OrientationPropertyId',
    'typelib_path', 'UIA_DragIsGrabbedPropertyId',
    'UIA_WindowWindowVisualStatePropertyId', 'OrientationType_None',
    'AutomationElementMode_None', 'UIA_ControlTypePropertyId',
    'UIA_TableItemPatternId', 'UIA_LocalizedLandmarkTypePropertyId',
    'UIA_SearchLandmarkTypeId', 'IUIAutomationInvokePattern',
    'UIA_Transform2ZoomMaximumPropertyId', 'UIA_FlowsFromPropertyId',
    'ZoomUnit_SmallDecrement', 'UIA_LinkAttributeId', 'HeadingLevel4',
    'UIA_Window_WindowOpenedEventId',
    'NotificationProcessing_ImportantAll',
    'UIA_FullDescriptionPropertyId', 'ScrollAmount_NoAmount',
    'StyleId_Heading2', 'IUIAutomationTablePattern',
    'UIA_RuntimeIdPropertyId', 'UIA_TransformCanRotatePropertyId',
    'TextUnit_Paragraph', 'IUIAutomationDragPattern',
    'UIA_RangeValuePatternId', 'IUIAutomationBoolCondition',
    'UIA_StylesFillPatternStylePropertyId', 'UIA_CulturePropertyId',
    'NavigateDirection_NextSibling', 'UIA_WindowPatternId',
    'UIA_SayAsInterpretAsAttributeId',
    'UIA_AsyncContentLoadedEventId',
    'UIA_IsSelectionItemPatternAvailablePropertyId',
    'StyleId_Heading8', 'ZoomUnit_SmallIncrement',
    'UIA_NativeWindowHandlePropertyId', 'UIA_CustomLandmarkTypeId',
    'UIA_OutlineColorPropertyId', 'StyleId_Subtitle',
    'UIA_HeadingLevelPropertyId', 'AnnotationType_Unknown',
    'UIA_UnderlineStyleAttributeId', 'AnnotationType_FormulaError',
    'IUIAutomationChangesEventHandler',
    'UIA_SplitButtonControlTypeId', 'HeadingLevel8',
    'ProviderOptions_RefuseNonClientSupport',
    'UIA_MarginTopAttributeId', 'SynchronizedInputType_KeyDown',
    'UIA_ExpandCollapsePatternId', 'UIA_CapStyleAttributeId',
    'UIA_CustomControlTypeId', 'IUIAutomationTextEditPattern',
    'UIA_StylesExtendedPropertiesPropertyId', 'CoalesceEventsOptions',
    'UIA_LegacyIAccessiblePatternId',
    'UIA_GridItemColumnSpanPropertyId',
    'UIA_LegacyIAccessibleKeyboardShortcutPropertyId',
    'ConnectionRecoveryBehaviorOptions',
    'UIA_LegacyIAccessibleValuePropertyId',
    'UIA_IsSpreadsheetItemPatternAvailablePropertyId',
    'NavigateDirection_LastChild', 'UIA_IsItalicAttributeId',
    'DockPosition_Top', 'UIA_AnnotationObjectsPropertyId',
    'OrientationType_Horizontal',
    'UIA_HostedFragmentRootsInvalidatedEventId',
    'UIA_AnnotationTargetPropertyId',
    'UIA_RangeValueLargeChangePropertyId',
    'UIA_Selection2LastSelectedItemPropertyId',
    'UIA_CheckBoxControlTypeId',
    'StructureChangeType_ChildrenInvalidated',
    'UIA_BoundingRectanglePropertyId', 'AnnotationType_Footnote',
    'IUIAutomationStylesPattern', 'UIA_DockDockPositionPropertyId',
    'Assertive', 'SynchronizedInputType_LeftMouseDown',
    'IUIAutomation', 'UIA_VirtualizedItemPatternId',
    'TextPatternRangeEndpoint_End', 'UIA_GridItemPatternId',
    'UIA_LegacyIAccessibleStatePropertyId',
    'UIA_AnnotationTypesAttributeId', 'TreeScope_Parent',
    'StyleId_Title', 'ExpandCollapseState_Collapsed',
    'UIA_GroupControlTypeId', 'UIA_DropTarget_DragEnterEventId',
    'NotificationProcessing_CurrentThenMostRecent',
    'UIA_StrikethroughStyleAttributeId', 'IUIAutomationTextPattern2',
    'UIA_LocalizedControlTypePropertyId',
    'NotificationProcessing_All', 'UIA_LineSpacingAttributeId',
    'DockPosition_Fill', 'UIA_ToolTipOpenedEventId',
    'UIA_Text_TextSelectionChangedEventId', 'UIA_TextPatternId',
    'TextUnit_Page',
    'UIA_IsCustomNavigationPatternAvailablePropertyId',
    'NavigateDirection_PreviousSibling', 'AnnotationType_Footer',
    'Library', 'UIA_IsHiddenAttributeId', 'UIA_MenuModeEndEventId',
    'SynchronizedInputType_LeftMouseUp',
    'UIA_IsTableItemPatternAvailablePropertyId',
    'IUIAutomationActiveTextPositionChangedEventHandler',
    'IUIAutomationLegacyIAccessiblePattern', 'ToggleState_Off',
    'UIA_TransformPattern2Id', 'IUIAutomation5', 'StyleId_Heading4',
    'TextUnit_Format', 'UIA_Text_TextChangedEventId',
    'StyleId_Heading7', 'UIA_ProcessIdPropertyId',
    'ProviderOptions_NonClientAreaProvider',
    'UIA_IsSpreadsheetPatternAvailablePropertyId', 'TextUnit_Line',
    'UIA_LegacyIAccessibleSelectionPropertyId',
    'UIA_LegacyIAccessibleRolePropertyId',
    'UIA_CalendarControlTypeId',
    'ProviderOptions_ProviderOwnsSetFocus',
    'AnnotationType_Sensitive', 'UIA_SpreadsheetPatternId',
    'ScrollAmount_SmallIncrement', 'OrientationType',
    'TreeTraversalOptions', 'HeadingLevel1',
    'UIA_IsTransformPatternAvailablePropertyId',
    'UIA_TitleBarControlTypeId',
    'ProviderOptions_UseClientCoordinates',
    'UIA_IsPasswordPropertyId', 'AnnotationType_DeletionChange',
    'WindowVisualState_Minimized', 'UIA_SayAsInterpretAsMetadataId',
    'UIA_Transform2ZoomMinimumPropertyId',
    'UIA_Invoke_InvokedEventId', 'UIA_HyperlinkControlTypeId',
    'IUIAutomationSpreadsheetPattern', 'UIA_MenuBarControlTypeId',
    'IUIAutomationProxyFactoryMapping', 'UIA_StatusBarControlTypeId',
    'TextEditChangeType_None',
    'UIA_ScrollVerticalScrollPercentPropertyId',
    'UIA_IsObjectModelPatternAvailablePropertyId', 'HeadingLevel5',
    'UIA_IsExpandCollapsePatternAvailablePropertyId',
    'IUIAutomationTextChildPattern', 'UIA_SliderControlTypeId',
    'UIA_IsReadOnlyAttributeId', 'UIA_VisualEffectsPropertyId',
    'UIA_WindowCanMaximizePropertyId', 'IUIAutomationGridPattern',
    'UIA_IsAnnotationPatternAvailablePropertyId',
    'UIA_ComboBoxControlTypeId', 'WindowInteractionState',
    'UIA_SelectionItemIsSelectedPropertyId',
    'NotificationProcessing_ImportantCurrentThenMostRecent',
    'UIA_CaretBidiModeAttributeId',
    'UIA_StrikethroughColorAttributeId',
    'UIA_DragDropEffectsPropertyId', 'UIA_ToolBarControlTypeId',
    'UIA_TransformPatternId', 'UIA_ItemTypePropertyId',
    'ProviderOptions_ServerSideProvider',
    'UIA_TableRowOrColumnMajorPropertyId', 'UIA_ListControlTypeId',
    'IUIAutomationSynchronizedInputPattern',
    'UIA_IsEnabledPropertyId', 'UIA_TreeControlTypeId',
    'UIA_IsSuperscriptAttributeId', 'ExpandCollapseState',
    'UIA_ItemContainerPatternId',
    'UIA_SpreadsheetItemAnnotationObjectsPropertyId',
    'UIA_IsRequiredForFormPropertyId', 'UIA_TabsAttributeId',
    'UIA_LabeledByPropertyId', 'StyleId_Heading9',
    'UIA_IsPeripheralPropertyId', 'UIA_TransformCanResizePropertyId',
    'PropertyConditionFlags_MatchSubstring',
    'UIA_SelectionSelectionPropertyId',
    'UIA_ScrollVerticallyScrollablePropertyId', 'HeadingLevel6',
    'OrientationType_Vertical', 'ProviderOptions',
    'NavigateDirection', 'DockPosition_Bottom',
    'UIA_ItemStatusPropertyId', 'UIA_GridItemColumnPropertyId',
    'UIA_ValueIsReadOnlyPropertyId',
    'UIA_IsScrollPatternAvailablePropertyId',
    'UIA_ScrollHorizontalViewSizePropertyId', 'StyleId_Normal',
    'IUIAutomationScrollItemPattern', 'UIA_BulletStyleAttributeId',
    'UIA_ProviderDescriptionPropertyId',
    'UIA_IsKeyboardFocusablePropertyId',
    'UIA_SynchronizedInputPatternId', 'UIA_AcceleratorKeyPropertyId',
    'UIA_CaretPositionAttributeId', 'ZoomUnit',
    'UIA_FillColorPropertyId',
    'UIA_TableItemRowHeaderItemsPropertyId',
    'UIA_IsDataValidForFormPropertyId',
    'StructureChangeType_ChildrenReordered',
    'UIA_Selection_InvalidatedEventId', 'NavigateDirection_Parent',
    'UIA_ToolTipClosedEventId', 'IUIAutomationSelectionItemPattern',
    'StyleId_BulletedList', 'UIA_IsOffscreenPropertyId',
    'UIA_LegacyIAccessibleHelpPropertyId', 'UIA_ValuePatternId',
    'ZoomUnit_NoAmount', 'UIA_AnnotationAnnotationTypeIdPropertyId',
    'ToggleState', 'UIA_AnnotationTypesPropertyId',
    'UIA_SelectionItem_ElementAddedToSelectionEventId',
    'UIA_IsLegacyIAccessiblePatternAvailablePropertyId',
    'IUIAutomationRangeValuePattern',
    'UIA_IsContentElementPropertyId',
    'UIA_SelectionItem_ElementRemovedFromSelectionEventId',
    'UIA_RangeValueValuePropertyId',
    'UIA_DropTargetDropTargetEffectPropertyId',
    'IUIAutomationValuePattern', 'NotificationKind_Other',
    'TextEditChangeType_CompositionFinalized',
    'StructureChangeType_ChildAdded', 'WindowVisualState',
    'UIA_HeaderItemControlTypeId', 'AnnotationType_ConflictingChange',
    'IUIAutomationSelectionPattern',
    'UIA_SpreadsheetItemFormulaPropertyId', 'ZoomUnit_LargeIncrement',
    'UIA_IsDragPatternAvailablePropertyId',
    'UIA_IsInvokePatternAvailablePropertyId', 'IUIAutomation4',
    'UIA_FlowsToPropertyId',
    'UIA_IsMultipleViewPatternAvailablePropertyId',
    'UIA_AnnotationPatternId', 'UIA_HelpTextPropertyId',
    'RowOrColumnMajor_RowMajor', 'PropertyConditionFlags_IgnoreCase',
    'UIA_DropTargetPatternId', 'HeadingLevel9',
    'IUIAutomationTransformPattern',
    'UIA_TextFlowDirectionsAttributeId', 'TreeScope_Ancestors',
    'IUIAutomationCondition', 'AnnotationType_Mathematics',
    'TreeScope', 'UIA_GridColumnCountPropertyId',
    'NotificationKind_ItemRemoved', 'IUIAutomationElementArray',
    'UIA_ScrollPatternId',
    'UIA_Selection2CurrentSelectedItemPropertyId',
    'IUIAutomationWindowPattern', 'UIA_ButtonControlTypeId',
    'UIA_AppBarControlTypeId', 'NotificationKind',
    'IUIAutomationTextRangeArray', 'UIA_FontNameAttributeId',
    'UIA_DescribedByPropertyId', 'UIA_IsControlElementPropertyId',
    'IUIAutomationSpreadsheetItemPattern',
    'SynchronizedInputType_RightMouseUp',
    'IUIAutomationCustomNavigationPattern',
    'IUIAutomationPropertyChangedEventHandler',
    'AnnotationType_ExternalChange', 'UIA_NamePropertyId',
    'UIA_EditControlTypeId', 'IUIAutomationElement',
    'StyleId_Heading6', 'UIA_Drag_DragStartEventId',
    'UIA_DropTarget_DroppedEventId', 'RowOrColumnMajor',
    'UIA_SemanticZoomControlTypeId', 'RowOrColumnMajor_Indeterminate',
    'UIA_TableRowHeadersPropertyId', 'TreeTraversalOptions_PostOrder',
    'UIA_TablePatternId', 'UIA_RangeValueSmallChangePropertyId',
    'UIA_LandmarkTypePropertyId',
    'UIA_RangeValueIsReadOnlyPropertyId',
    'UIA_GridItemContainingGridPropertyId', 'IUIAutomationElement6',
    'UIA_WindowCanMinimizePropertyId',
    'TextEditChangeType_AutoComplete',
    'NotificationProcessing_ImportantMostRecent',
    'UIA_InputDiscardedEventId',
    'UIA_IsValuePatternAvailablePropertyId', 'UIA_ThumbControlTypeId',
    'IRawElementProviderSimple', 'UIA_SelectionItemPatternId',
    'UIA_ImageControlTypeId', 'UIA_PaneControlTypeId',
    'UIA_MultipleViewSupportedViewsPropertyId', 'StructureChangeType',
    'UIA_SelectionCanSelectMultiplePropertyId',
    'ProviderOptions_OverrideProvider',
    'TreeTraversalOptions_LastToFirstOrder',
    'IUIAutomationTextRange2', 'IUIAutomationSelectionPattern2',
    'IUIAutomationOrCondition', 'TreeTraversalOptions_Default',
    'UIA_GridRowCountPropertyId',
    'UIA_IsStylesPatternAvailablePropertyId',
    'UIA_IsActiveAttributeId',
    'UIA_ScrollHorizontalScrollPercentPropertyId',
    'StructureChangeType_ChildRemoved', 'UIA_DocumentControlTypeId',
    'StructureChangeType_ChildrenBulkAdded', 'HeadingLevel_None',
    'IUIAutomationProxyFactoryEntry', 'StyleId_Emphasis',
    'UIA_AccessKeyPropertyId', 'UIA_StructureChangedEventId',
    'IUIAutomationTextRange3', 'TreeScope_Subtree',
    'TextPatternRangeEndpoint_Start',
    'UIA_RangeValueMinimumPropertyId', 'IUIAutomationTreeWalker',
    'UIA_SpinnerControlTypeId',
    'UIA_IsGridPatternAvailablePropertyId', 'UIA_LevelPropertyId',
    'AnnotationType_TrackChanges', 'UIA_ObjectModelPatternId',
    'SupportedTextSelection_None', 'AutomationElementMode_Full',
    'UIA_ToggleToggleStatePropertyId', 'UIA_MenuClosedEventId',
    'ProviderOptions_UseComThreading',
    'IUIAutomationItemContainerPattern', 'TextEditChangeType',
    'UIA_SystemAlertEventId', 'UIA_FormLandmarkTypeId',
    'IUIAutomationTransformPattern2',
    'UIA_DragGrabbedItemsPropertyId', 'UIA_AnimationStyleAttributeId',
    'AnnotationType_UnsyncedChange', 'UIA_CultureAttributeId',
    'UIA_WindowWindowInteractionStatePropertyId',
    'IUIAutomationTextPattern', 'UIA_AriaRolePropertyId',
    'PropertyConditionFlags_None',
    'IUIAutomationFocusChangedEventHandler',
    'UIA_LegacyIAccessibleDescriptionPropertyId',
    'UIA_FontSizeAttributeId', 'UIA_DataGridControlTypeId',
    'UIA_StylesStyleIdPropertyId',
    'UIA_Selection2ItemCountPropertyId',
    'UIA_IsDockPatternAvailablePropertyId', 'StyleId_NumberedList',
    'IUIAutomationElement3', 'UIA_IsWindowPatternAvailablePropertyId',
    'IUIAutomationPropertyCondition',
    'UIA_IsScrollItemPatternAvailablePropertyId',
    'NotificationKind_ActionCompleted', 'UIA_ValueValuePropertyId',
    'UIA_IsTransformPattern2AvailablePropertyId',
    'UIA_ScrollBarControlTypeId', 'DockPosition_None',
    'StyleId_Heading3', 'UIA_MarginTrailingAttributeId',
    'UIA_LayoutInvalidatedEventId',
    'UIA_IsTablePatternAvailablePropertyId',
    'UIA_IndentationTrailingAttributeId', 'AnnotationType_Endnote',
    'UIA_DataItemControlTypeId',
    'IUIAutomationTextEditTextChangedEventHandler',
    'ZoomUnit_LargeDecrement', 'Off',
    'UIA_SpreadsheetItemAnnotationTypesPropertyId',
    'UIA_ToolTipControlTypeId', 'UIA_RangeValueMaximumPropertyId',
    'ScrollAmount', 'UIA_SelectionItemSelectionContainerPropertyId',
    'UIA_IndentationFirstLineAttributeId',
    'UIA_LiveSettingPropertyId', 'UIA_HasKeyboardFocusPropertyId',
    'UIA_MenuControlTypeId', 'IUIAutomationTogglePattern',
    'UIA_PositionInSetPropertyId', 'UIA_AnnotationDateTimePropertyId',
    'UIA_CustomNavigationPatternId', 'UIA_Drag_DragCancelEventId',
    'SupportedTextSelection_Single',
    'IUIAutomationVirtualizedItemPattern',
    'UIA_WindowIsTopmostPropertyId', 'UIA_OverlineColorAttributeId',
    'IUIAutomationTextRange', 'NotificationKind_ItemAdded',
    'NavigateDirection_FirstChild', 'UIA_NavigationLandmarkTypeId',
    'SynchronizedInputType_RightMouseDown', 'UIA_ScrollItemPatternId',
    'IUIAutomationEventHandlerGroup', 'SynchronizedInputType',
    'TextUnit', 'UIA_DropTargetDropTargetEffectsPropertyId',
    'UIA_Transform2CanZoomPropertyId',
    'WindowInteractionState_BlockedByModalWindow',
    'UIA_StylesPatternId', 'UIA_TogglePatternId',
    'IUIAutomationAndCondition',
    'UIA_IsSelectionPatternAvailablePropertyId', 'IUIAutomation6',
    'NotificationKind_ActionAborted', 'DockPosition_Left',
    'UIA_TableColumnHeadersPropertyId', 'IUIAutomationEventHandler',
    'IUIAutomationElement9',
    'StructureChangeType_ChildrenBulkRemoved',
    'UIA_IsGridItemPatternAvailablePropertyId',
    'UIA_FrameworkIdPropertyId', 'HeadingLevel7',
    'UIA_StylesShapePropertyId',
    'UIA_IsVirtualizedItemPatternAvailablePropertyId',
    'IUIAutomationNotCondition', 'TextUnit_Document',
    'IUIAutomation3', 'UIA_GridItemRowSpanPropertyId',
    'IUIAutomationNotificationEventHandler',
    'UIA_AriaPropertiesPropertyId', 'UIA_FillTypePropertyId',
    'UIA_WindowControlTypeId',
    'UIA_SelectionItem_ElementSelectedEventId',
    'SupportedTextSelection_Multiple', 'IUIAutomationElement7',
    'UIA_TransformCanMovePropertyId', 'ToggleState_On',
    'TextEditChangeType_Composition', 'UIA_TextControlTypeId',
    'UIA_SeparatorControlTypeId', 'UIA_IndentationLeadingAttributeId',
    'UIA_IsTextPattern2AvailablePropertyId',
    'UIA_CenterPointPropertyId', 'AnnotationType_DataValidationError',
    'NotificationProcessing', 'UIA_SpreadsheetItemPatternId',
    'UIA_TextEdit_ConversionTargetChangedEventId',
    'UIA_IsSynchronizedInputPatternAvailablePropertyId',
    'UIA_AutomationIdPropertyId', 'CUIAutomation',
    'SynchronizedInputType_KeyUp',
    'UIA_IsTextPatternAvailablePropertyId',
    'UIA_ScrollHorizontallyScrollablePropertyId',
    'UIA_InputReachedOtherElementEventId',
    'IUIAutomationTableItemPattern', 'TreeScope_None',
    'IUIAutomationAnnotationPattern', 'UIA_TableControlTypeId',
    'TextUnit_Word', 'StyleId_Quote', 'ExpandCollapseState_LeafNode',
    'AnnotationType_Highlighted', 'StyleId_Custom',
    'UIA_MainLandmarkTypeId', 'ScrollAmount_LargeIncrement',
    'UIA_ControllerForPropertyId', 'UIA_HeaderControlTypeId',
    'UIA_OptimizeForVisualContentPropertyId',
    'IUIAutomationGridItemPattern', 'UIA_OutlineStylesAttributeId',
    'TreeScope_Children', 'UIA_StylesFillColorPropertyId',
    'ScrollAmount_LargeDecrement', 'UIA_ForegroundColorAttributeId',
    'UIA_MarginLeadingAttributeId',
    'UIA_SelectionActiveEndAttributeId', 'ExtendedProperty',
    'AnnotationType_AdvancedProofingIssue',
    'TextEditChangeType_AutoCorrect', 'TreeScope_Element',
    'UIA_UnderlineColorAttributeId', 'PropertyConditionFlags',
    'UIA_AnnotationAuthorPropertyId',
    'ConnectionRecoveryBehaviorOptions_Enabled', 'IAccessible',
    'UIA_StylesStyleNamePropertyId',
    'UIA_AnnotationObjectsAttributeId', 'UIA_TextChildPatternId',
    'IUIAutomationScrollPattern', 'UIA_StyleNameAttributeId',
    'AnnotationType_Header', 'StyleId_Heading5',
    'UIA_GridItemRowPropertyId', 'UIA_SummaryChangeId',
    'UIA_OverlineStyleAttributeId', 'UIA_RadioButtonControlTypeId',
    'UIA_TreeItemControlTypeId', 'UIA_Transform2ZoomLevelPropertyId',
    'CoalesceEventsOptions_Enabled', 'Polite', 'LiveSetting',
    'UIA_SizeOfSetPropertyId', 'IUIAutomationExpandCollapsePattern',
    'AnnotationType_GrammarError', 'UIA_ClassNamePropertyId',
    'UIA_TextEdit_TextChangedEventId', 'UIA_TabControlTypeId',
    'UIA_GridPatternId', 'AnnotationType_FormatChange',
    'AnnotationType_CircularReferenceError',
    'UIA_AutomationFocusChangedEventId', 'HeadingLevel2',
    'IUIAutomationElement4', 'UIA_TextPattern2Id',
    'WindowVisualState_Normal', 'UIA_IsDialogPropertyId',
    'UIA_Selection2FirstSelectedItemPropertyId', 'DockPosition_Right',
    'CUIAutomation8', 'UIA_ListItemControlTypeId',
    'AnnotationType_Author', 'IUIAutomationCacheRequest',
    'ExpandCollapseState_PartiallyExpanded', 'UIA_ChangesEventId',
    'WindowInteractionState_NotResponding',
    'UIA_MultipleViewPatternId', 'AnnotationType_Comment',
    'AnnotationType_MoveChange', 'IUIAutomationElement8',
    'UIA_LegacyIAccessibleChildIdPropertyId',
    'ToggleState_Indeterminate', 'UIA_WindowIsModalPropertyId',
    'UIA_IsItemContainerPatternAvailablePropertyId',
    'UIA_Drag_DragCompleteEventId', 'TextUnit_Character',
    'HeadingLevel3', 'UIA_StylesFillPatternColorPropertyId',
    'UIA_NotificationEventId', 'UIA_RotationPropertyId',
    'TextPatternRangeEndpoint', 'ScrollAmount_SmallDecrement',
    'UIA_HorizontalTextAlignmentAttributeId',
    'IUIAutomationDropTargetPattern', 'IUIAutomationDockPattern',
    'UIA_MenuItemControlTypeId', 'NotificationProcessing_MostRecent'
]

